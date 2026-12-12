"""Vector primitives for Chinese monochrome academic diagrams."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import groupby
from math import hypot, isfinite
from pathlib import Path
from unicodedata import category

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

DASH = (3.2, 2.25)
FONT_FILES = {
    "song": (("Songti.ttc", 6), ("simsun.ttc", 0), ("simsun.ttf", 0)),
    "song_bold": (("Songti.ttc", 1),),
    "times": (("Times New Roman.ttf", 0), ("times.ttf", 0)),
    "times_bold": (("Times New Roman Bold.ttf", 0), ("timesbd.ttf", 0)),
    "times_italic": (("Times New Roman Italic.ttf", 0), ("timesi.ttf", 0)),
}


@dataclass(frozen=True)
class Span:
    """A text run. Size and baseline shift are relative to the line's em."""

    text: str
    italic: bool = False
    scale: float = 1.0
    rise: float = 0.0


def font_dirs(font_dir):
    home = Path.home()
    standard = [
        Path("/System/Library/Fonts/Supplemental"),
        Path("/Library/Fonts"),
        home / "Library/Fonts",
        Path("C:/Windows/Fonts"),
        Path("/usr/share/fonts/truetype/msttcorefonts"),
        home / ".local/share/fonts",
    ]
    if font_dir is not None:
        candidate = Path(font_dir).expanduser()
        if not candidate.is_dir():
            raise FileNotFoundError(f"Font directory does not exist: {candidate}")
        return [candidate, *standard]
    return standard


def register_fonts(font_dir):
    catalogs = [
        {face.name.casefold(): face for face in directory.iterdir() if face.is_file()}
        for directory in font_dirs(font_dir)
        if directory.is_dir()
    ]
    fonts = {}
    song_file = None
    for role, choices in FONT_FILES.items():
        match = next(
            ((catalog[name.casefold()], idx)
             for catalog in catalogs for name, idx in choices if name.casefold() in catalog),
            None,
        )
        if match is None:
            continue
        file, idx = match
        if role == "song":
            song_file = file
        if role == "song_bold" and file != song_file:
            continue
        font = TTFont(f"Paper-{role}-{file}", str(file), subfontIndex=idx)
        postscript = font.face.name.lower()
        family = b"timesnewroman" if role.startswith("times") else (b"songti", b"simsun", b"stsong")
        if not postscript.startswith(family):
            raise ValueError(f"{file} does not contain the expected face for {role}: {font.face.name!r}")
        pdfmetrics.registerFont(font)
        fonts[role] = font.fontName

    for role in ("song", "times"):
        if role not in fonts:
            family = "SimSun or Songti SC" if role == "song" else "Times New Roman"
            raise FileNotFoundError(f"{family} was not found. Pass font_dir with the installed font files.")
    return fonts


def uses_times(ch):
    return ch.isascii() or ch in "·′″" or "\u0370" <= ch <= "\u03ff" or category(ch) == "Sm"


class Diagram:
    """One-page vector canvas. Coordinates use points from the upper left."""

    def __init__(self, filename, *, ratio=(16, 9), width_mm=None, title="", font_dir=None):
        if any(not isinstance(n, int) or n <= 0 for n in ratio):
            raise ValueError("The aspect ratio must contain two positive integers.")
        aspect = Fraction(*ratio)
        if width_mm is not None and (not isfinite(width_mm) or width_mm <= 0):
            raise ValueError("width_mm must be positive and finite.")
        self.width = (width_mm * 72 / 25.4 if width_mm is not None
                      else 552.96 if aspect == Fraction(16, 9) else 552.0)
        self.height = self.width / float(aspect)
        self._start(filename, title, font_dir)

    def _start(self, filename, title, font_dir):
        self.fonts = register_fonts(font_dir)
        self.canvas = Canvas(str(filename), pagesize=(self.width, self.height), pageCompression=1,
                             initialFontName=self.fonts["song"])
        self.canvas.setTitle(title)
        self.canvas.setFillGray(1)
        self.canvas.rect(0, 0, self.width, self.height, stroke=0, fill=1)
        self.canvas.setFillGray(0)
        self.canvas.setStrokeGray(0)
        self.canvas.setLineCap(0)
        self.canvas.setLineJoin(0)

    def _layout(self, value, size, bold):
        items = [value] if isinstance(value, (str, Span)) else value
        for item in items:
            span = Span(item) if isinstance(item, str) else item
            if any(ch in span.text for ch in "\r\n\t"):
                raise ValueError("Use lines() and spaces to lay out multiline text.")
            for times, characters in groupby(span.text, key=uses_times):
                if times:
                    role = "times_italic" if span.italic else "times_bold" if bold else "times"
                    if span.italic and role not in self.fonts:
                        raise FileNotFoundError("Times New Roman Italic is needed for variable spans.")
                    face = self.fonts.get(role, self.fonts["times"])
                else:
                    face = self.fonts.get("song_bold", self.fonts["song"]) if bold else self.fonts["song"]
                value = "".join(characters)
                coverage = pdfmetrics.getFont(face).face.charToGlyph
                for ch in value:
                    if ord(ch) not in coverage:
                        raise ValueError(f"Missing glyph U+{ord(ch):04X} ({ch}) in {face}")
                yield value, face, span.scale * size, span.rise * size

    @staticmethod
    def _run_width(run):
        text, face, size, _ = run
        return pdfmetrics.stringWidth(text, face, size)

    def measure(self, value, *, size=8.0, bold=False):
        return sum(self._run_width(run) for run in self._layout(value, size, bold))

    def text(self, x, y, value, *, size=8.0, bold=False, align="left", max_width=None):
        runs = list(self._layout(value, size, bold))
        width = sum(self._run_width(run) for run in runs)
        if max_width is not None and width > max_width + 0.001:
            raise ValueError(f"Text width {width:.2f} pt exceeds {max_width:.2f} pt: {value!r}")
        x -= width * {"left": 0, "center": 0.5, "right": 1}[align]
        text = self.canvas.beginText(x, self.height - y)
        for run in runs:
            content, face, font_size, rise = run
            text.setFont(face, font_size)
            text.setRise(rise)
            text.textOut(content)
        self.canvas.drawText(text)

    def lines(self, x, first_baseline, values, *, lead=10.5, **text_options):
        for i, value in enumerate(values):
            self.text(x, first_baseline + i * lead, value, **text_options)

    def _path(self, points, weight, dashed, *, close=False, fill=False):
        self.canvas.saveState()
        self.canvas.setLineWidth(weight)
        if dashed:
            self.canvas.setDash(DASH)
        p = self.canvas.beginPath()
        x, y = points[0]
        p.moveTo(x, self.height - y)
        for x, y in points[1:]:
            p.lineTo(x, self.height - y)
        if close:
            p.close()
        self.canvas.drawPath(p, stroke=int(not fill), fill=int(fill))
        self.canvas.restoreState()

    def rect(self, x, y, width, height, *, weight=0.63, dashed=False):
        self._path([(x, y), (x + width, y), (x + width, y + height), (x, y + height)],
                   weight, dashed, close=True)

    def diamond(self, x, y, width, height, *, weight=0.75):
        self._path([(x - width / 2, y), (x, y - height / 2),
                    (x + width / 2, y), (x, y + height / 2)],
                   weight, False, close=True)

    @staticmethod
    def _check_connector(points):
        if len(points) < 2:
            raise ValueError("A connector requires at least two vertices.")
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if (x1, y1) == (x2, y2) or (x1 != x2 and y1 != y2):
                raise ValueError("Each connector segment must be horizontal or vertical and nonzero.")

    def line(self, points, *, weight=0.65, dashed=False):
        self._check_connector(points)
        self._path(points, weight, dashed)

    def arrow(self, points, *, weight=0.65, dashed=False, depth=4.5, half_width=2.0):
        self._check_connector(points)
        x, y = points[-1]
        prev_x, prev_y = points[-2]
        length = hypot(x - prev_x, y - prev_y)
        if not 0 < depth < length or half_width <= 0:
            raise ValueError("The final segment must be longer than a positive arrowhead.")
        dx, dy = (x - prev_x) / length, (y - prev_y) / length
        bx, by = x - depth * dx, y - depth * dy
        self._path([*points[:-1], (bx + 0.3 * dx, by + 0.3 * dy)], weight, dashed)
        self._path([(x, y), (bx - half_width * dy, by + half_width * dx),
                    (bx + half_width * dy, by - half_width * dx)],
                   weight, False, close=True, fill=True)

    def caption(self, value, *, size=10.5, baseline=None):
        self.text(self.width / 2, self.height - 7 if baseline is None else baseline,
                  value, size=size, align="center", max_width=self.width - 16)

    def save(self):
        self.canvas.showPage()
        self.canvas.save()

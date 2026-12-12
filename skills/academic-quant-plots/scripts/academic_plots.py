"""Reusable journal-scale styling for Chinese quantitative figures."""

from contextlib import contextmanager
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import warnings

import matplotlib as mpl
from matplotlib import colors, font_manager as fm, pyplot as plt
from matplotlib.image import AxesImage, FigureImage
from cycler import cycler
from fontTools.merge import Merger
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTCollection, TTFont
from fontTools.ttLib.scaleUpem import scale_upem
from PIL import Image, ImageChops

COLOR = {
    "ink": "#20252A", "navy": "#244A70", "teal": "#156D67", "oxide": "#9A4936",
    "gray": "#5A626C", "grid": "#E1E5E8", "light": "#D0D7DC", "white": "#FFFFFF",
}
GRAYSCALE = {
    "ink": "#202020", "navy": "#232323", "teal": "#606060", "oxide": "#424242",
    "gray": "#777777", "grid": "#E5E5E5", "light": "#D2D2D2", "white": "#FFFFFF",
}
SERIES = (
    ("navy", "-", "o", None),
    ("teal", "--", "s", "///"),
    ("oxide", "-.", "^", "xx"),
    ("gray", ":", "D", ".."),
)
CJK_FAMILIES = ("SimSun", "Songti SC", "STSong")
LATIN_FAMILIES = ("Times New Roman",)
_FONT_WORK = None
_LAYOUT_TABLES = ("GDEF", "GPOS", "GSUB", "kern", "DSIG")
_PANEL_CAPTION = "academic-quant-panel-caption"
_MAIN_CAPTION = "academic-quant-main-caption"


def _installed_font(families):
    for family in families:
        try:
            return Path(fm.findfont(fm.FontProperties(family=[family]), fallback_to_default=False))
        except ValueError:
            continue
    return None


@lru_cache(maxsize=None)
def _collection_face(file, families, index):
    global _FONT_WORK
    with TTCollection(file, lazy=True) as collection:
        if index is None:
            choices = [
                (i, font["name"].getBestFamilyName(), font["name"].getBestSubFamilyName())
                for i, font in enumerate(collection.fonts)
            ]
            candidates = [
                i for family in families for i, name, weight in choices
                if name == family and weight.casefold() in {"regular", "roman", "book", "normal"}
            ]
            if not candidates:
                raise ValueError(f"Select the regular face index in font collection {file}.")
            index = candidates[0]
        if not 0 <= index < len(collection.fonts):
            raise ValueError(f"Face index {index} is outside font collection {file}.")
        font = collection.fonts[index]
        if _FONT_WORK is None:
            _FONT_WORK = TemporaryDirectory(prefix="academic-quant-fonts-")
        suffix = ".otf" if font.sfntVersion == "OTTO" else ".ttf"
        target = Path(_FONT_WORK.name) / f"face-{_collection_face.cache_info().currsize}{suffix}"
        font.save(target)
        return target


def _font_path(families, file, index):
    path = Path(file).expanduser() if file else _installed_font(families)
    if path is None:
        raise FileNotFoundError(f"Install {' / '.join(families)} or pass a font file to publication_style().")
    path = path.resolve(strict=True)
    if path.suffix.lower() in {".ttc", ".otc"}:
        path = _collection_face(path, families, index)
    elif index is not None:
        raise ValueError(f"A face index is only used with a font collection: {path}")

    return path


def _register(path):
    if not any(item.fname == str(path) for item in fm.fontManager.ttflist):
        fm.fontManager.addfont(str(path))
    return fm.FontProperties(fname=path).get_name()


def _drop_tables(font, names):
    for name in names:
        if name in font:
            del font[name]


@lru_cache(maxsize=None)
def _mixed_family(latin_path, song_path):
    # MathText uses one face for text outside dollars in mixed labels.
    # Retain Latin outlines from Times and Chinese outlines from Songti.
    with TemporaryDirectory(prefix="academic-quant-build-") as scratch:
        root = Path(scratch)
        latin_file, song_file = root / "latin.ttf", root / "song.ttf"
        with TTFont(latin_path) as latin, TTFont(song_path) as song:
            if "glyf" not in latin or "glyf" not in song:
                raise ValueError("Use TrueType-outline faces for mixed Chinese and MathText labels.")
            picked = {cp for cp in latin.getBestCmap() if 0x20 <= cp < 0x250
                      or 0x2000 <= cp < 0x2070 or 0x2190 <= cp < 0x2240}
            _drop_tables(latin, (*_LAYOUT_TABLES, "LTSH", "VDMX", "hdmx", "fpgm",
                                 "prep", "cvt ", "PCLT", "JSTF", "gasp"))
            options = Options()
            options.drop_tables += _LAYOUT_TABLES
            subsetter = Subsetter(options=options)
            subsetter.populate(unicodes=picked)
            subsetter.subset(latin)
            scale_upem(latin, song["head"].unitsPerEm)
            latin.save(latin_file)

            _drop_tables(song, (*_LAYOUT_TABLES, "feat", "meta", "morx", "vhea", "vmtx"))
            for table in song["cmap"].tables:
                if table.isUnicode():
                    for cp in table.cmap.keys() & picked:
                        del table.cmap[cp]
            song.save(song_file)

        merged = Merger().merge([str(latin_file), str(song_file)])
        idx = _mixed_family.cache_info().currsize
        family = f"AcademicSongTimes{idx}"
        for record in merged["name"].names:
            if record.nameID in {1, 4, 6, 16, 21}:
                value = family if record.nameID in {1, 16, 21} else f"{family}-Regular"
                record.string = value.encode(record.getEncoding())
        global _FONT_WORK
        if _FONT_WORK is None:
            _FONT_WORK = TemporaryDirectory(prefix="academic-quant-fonts-")
        target = Path(_FONT_WORK.name) / f"mixed-{idx}.ttf"
        merged.save(target)
        merged.close()
    return _register(target)


def _palette(mode):
    if mode == "color":
        return COLOR
    if mode == "grayscale":
        return GRAYSCALE
    raise ValueError("mode must be color or grayscale")


def _series(index):
    if not 0 <= index < len(SERIES):
        raise ValueError("Choose a series index from 0 to 3; style other series explicitly.")
    return SERIES[index]


@dataclass(frozen=True)
class PlotStyle:
    mode: str

    @property
    def palette(self):
        return _palette(self.mode)

    def tint(self, role, strength=.16):
        if not 0 <= strength <= 1:
            raise ValueError("Tint strength must be between 0 and 1.")
        return tuple(1 - (1 - value) * strength for value in colors.to_rgb(self.palette[role]))

    def axes(self, ax, xlabel=None, ylabel=None, *, grid="y"):
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(False)
        if grid:
            ax.grid(axis=grid, color=self.palette["grid"], linewidth=.47)
        if xlabel is not None:
            ax.set_xlabel(xlabel, labelpad=4)
        if ylabel is not None:
            ax.set_ylabel(ylabel, labelpad=4)

    def line(self, ax, x, y, label=None, *, series=0, markers=True, **kwargs):
        role, pattern, marker, _ = _series(series)
        options = dict(color=self.palette[role], linestyle=pattern, marker=marker if markers else None,
                       markersize=3.25, markerfacecolor="white", markeredgewidth=.8, linewidth=1.23)
        options.update(kwargs)
        return ax.plot(x, y, label=label, **options)[0]

    def bar_style(self, series=0):
        role, _, _, hatch = _series(series)
        ink = self.palette[role]
        return dict(facecolor=ink if hatch is None else "white", edgecolor=ink, hatch=hatch, linewidth=.75)

    def legend(self, ax, *, columns=1, location=None, **kwargs):
        options = dict(ncol=columns, frameon=False, handlelength=2.1, handletextpad=.47,
                       columnspacing=.9, labelspacing=.34, borderaxespad=0)
        if location is None:
            options.update(loc="lower left", bbox_to_anchor=(0, 1.035))
        else:
            options.update(loc=location, borderaxespad=.45)
        options.update(kwargs)
        return ax.legend(**options)


@contextmanager
def publication_style(*, mode="color", cjk_font=None, latin_font=None, cjk_index=None, latin_index=None):
    """Apply scoped type and line styles; create and export inside this context."""
    palette = _palette(mode)
    cjk_path = _font_path(CJK_FAMILIES, cjk_font, cjk_index)
    latin_path = _font_path(LATIN_FAMILIES, latin_font, latin_index)
    latin = _register(latin_path)
    main_family = _mixed_family(latin_path, cjk_path)
    with mpl.rc_context({
        "font.family": [main_family], "font.size": 8.0,
        "axes.prop_cycle": cycler(color=[palette[role] for role, _, _, _ in SERIES])
                           + cycler(linestyle=[pattern for _, pattern, _, _ in SERIES]),
        "mathtext.fontset": "custom", "mathtext.rm": latin,
        "mathtext.it": f"{latin}:italic", "mathtext.bf": f"{latin}:bold",
        "mathtext.fallback": "stix", "axes.unicode_minus": True,
        "axes.linewidth": .65, "axes.labelsize": 8.3,
        "axes.labelcolor": palette["ink"], "axes.edgecolor": palette["ink"],
        "text.color": palette["ink"], "xtick.color": palette["ink"], "ytick.color": palette["ink"],
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.labelsize": 7.7, "ytick.labelsize": 7.7,
        "xtick.major.size": 3, "ytick.major.size": 3,
        "xtick.major.width": .6, "ytick.major.width": .6,
        "legend.fontsize": 7.45, "legend.frameon": False,
        "pdf.fonttype": 42, "pdf.use14corefonts": False, "ps.fonttype": 42,
        "hatch.linewidth": .45, "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.dpi": 600, "savefig.bbox": None, "savefig.transparent": False,
    }):
        yield PlotStyle(mode)


def make_figure(*, width_mm=180, height_mm=95, nrows=1, ncols=1, **kwargs):
    if width_mm <= 0 or height_mm <= 0:
        raise ValueError("Figure width and height must be positive.")
    return plt.subplots(nrows, ncols, figsize=(width_mm / 25.4, height_mm / 25.4), **kwargs)


def panel_caption(ax, label, *, gap_pt=8, size=8.5, align_with=()):
    """Place a caption below x-axis text, optionally sharing a row baseline."""
    fig = ax.figure
    group = (ax, *align_with)
    if any(peer.figure is not fig for peer in group):
        raise ValueError("Aligned panel captions must share a figure.")
    fig.draw_without_rendering()
    lows = []
    for peer in group:
        lows.append(peer.get_window_extent().ymin)
        axis_box = peer.xaxis.get_tightbbox()
        if axis_box is not None:
            lows.append(axis_box.ymin)
    box = ax.get_window_extent()
    x, y = fig.transFigure.inverted().transform(
        (box.x0 + box.width / 2, min(lows) - gap_pt * fig.dpi / 72))
    return fig.text(x, y, label, ha="center", va="top", fontsize=size, gid=_PANEL_CAPTION)


def _validate_canvas(fig, main):
    fig.draw_without_rendering()
    page_width, page_height = fig.get_size_inches()
    tolerance = .008
    content = fig.get_tightbbox()
    if (content.x0 < -tolerance or content.y0 < -tolerance
            or content.x1 > page_width + tolerance or content.y1 > page_height + tolerance):
        raise ValueError("A label or artist extends beyond the page. Increase the margins or figure size.")
    if main is not None:
        main_box = main.get_window_extent()
        if any(main_box.overlaps(artist.get_window_extent())
               for artist in fig.texts if artist.get_gid() == _PANEL_CAPTION):
            raise ValueError("The main caption overlaps a panel caption. Increase the bottom margin.")


def _grayscale_png(path):
    with Image.open(path) as opened:
        rgb = opened.convert("RGB")
        r, g, b = rgb.split()
    if ImageChops.difference(r, g).getbbox() or ImageChops.difference(g, b).getbbox():
        raise ValueError("The grayscale figure contains color. Check custom artist colors against the grayscale palette.")
    r.save(path, dpi=(600, 600), optimize=True)


def export_figure(fig, stem, *, title="", show_caption=True, mode="color", caption_bottom_mm=3):
    """Save the physical-size, vector PDF and a white-background 600 dpi PNG."""
    _palette(mode)
    if any(isinstance(artist, (AxesImage, FigureImage)) or artist.get_rasterized()
           for artist in fig.findobj()) or any(ax.get_rasterization_zorder() is not None for ax in fig.axes):
        raise ValueError("Vector export requires plots drawn as lines, paths, or patches.")
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    pdf = stem.parent / f"{stem.name}.pdf"
    png = stem.parent / f"{stem.name}.png"
    for artist in list(fig.texts):
        if artist.get_gid() == _MAIN_CAPTION:
            artist.remove()
    main = None
    if show_caption and title:
        main = fig.text(.5, caption_bottom_mm / (25.4 * fig.get_figheight()), title,
                        ha="center", va="bottom", fontsize=10, gid=_MAIN_CAPTION)
    with warnings.catch_warnings():
        warnings.filterwarnings("error", message=r"Glyph .* missing from font")
        _validate_canvas(fig, main)
        with TemporaryDirectory(prefix="academic-export-", dir=stem.parent) as scratch:
            pdf_stage = Path(scratch) / "figure.pdf"
            png_stage = Path(scratch) / "figure.png"
            fig.savefig(pdf_stage, facecolor="white", metadata={"Title": title}, bbox_inches=None)
            fig.savefig(png_stage, facecolor="white", dpi=600, bbox_inches=None)
            if mode == "grayscale":
                _grayscale_png(png_stage)
            pdf_stage.replace(pdf)
            png_stage.replace(png)
    return pdf, png

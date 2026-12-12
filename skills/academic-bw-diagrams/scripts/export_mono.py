"""Render a one-page diagram PDF to a verified grayscale 1-bit PNG."""

import argparse
from fractions import Fraction
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile

from PIL import Image
from pypdf import PdfReader


def pixel_size(width, height, dpi):
    ratio = width / height
    integer_ratio = Fraction(ratio).limit_denominator(100)
    if abs(ratio - float(integer_ratio)) < 2e-6:
        units = max(1, round(width * dpi / (72 * integer_ratio.numerator)))
        return units * integer_ratio.numerator, units * integer_ratio.denominator
    return max(1, round(width * dpi / 72)), max(1, round(height * dpi / 72))


def export_mono(pdf, png, dpi=600, threshold=128):
    pdf, png = Path(pdf), Path(png)
    if dpi <= 0 or not 1 <= threshold <= 254:
        raise ValueError("Use a positive DPI and a threshold between 1 and 254.")
    if png.suffix.lower() != ".png":
        raise ValueError("The output filename must end in .png.")
    renderer = shutil.which("pdftoppm")
    if renderer is None:
        raise FileNotFoundError("Poppler's pdftoppm is required.")
    reader = PdfReader(pdf)
    if len(reader.pages) != 1:
        raise ValueError("A diagram export expects a single-page PDF.")
    (page,) = reader.pages
    width, height = float(page.mediabox.width), float(page.mediabox.height)
    if page.rotation % 180:
        width, height = height, width
    target = pixel_size(width, height, dpi)

    with tempfile.TemporaryDirectory() as workspace:
        prefix = Path(workspace) / "render"
        subprocess.run(
            [renderer, "-singlefile", "-gray", "-scale-to-x", str(target[0]), "-scale-to-y",
             str(target[1]), str(pdf.resolve()), str(prefix)], check=True,
        )
        with Image.open(prefix.with_suffix(".pgm")) as raster:
            gray = raster if raster.size == target else raster.resize(target, Image.Resampling.LANCZOS)
            table = [0] * threshold + [255] * (256 - threshold)
            mono = gray.point(table, mode="1")
            mono.save(png, dpi=(dpi, dpi), optimize=True)

    with png.open("rb") as output:
        header = output.read(26)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise RuntimeError("The renderer did not produce a PNG.")
    if struct.unpack(">IIBB", header[16:26]) != (*target, 1, 0):
        raise RuntimeError("The PNG is not monochrome or has unexpected dimensions.")
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("png", type=Path)
    parser.add_argument("--dpi", type=int, default=600)
    parser.add_argument("--threshold", type=int, default=128)
    args = parser.parse_args()
    width, height = export_mono(args.pdf, args.png, args.dpi, args.threshold)
    print(f"{args.png}: {width} × {height}, {args.dpi} dpi, 1-bit")


if __name__ == "__main__":
    main()

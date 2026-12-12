#!/usr/bin/env python3
"""Package 2K slide images (P01..PNN) into full-bleed 16:9 PPTX and PDF deliverables."""

from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches

SLIDE_W_IN = 13.333333
SLIDE_H_IN = 7.5


def collect_slides(slides_dir: Path) -> list[Path]:
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    files = sorted([p for p in slides_dir.iterdir() if p.is_file() and p.suffix.lower() in exts])
    if not files:
        raise SystemExit(f"No slide images found in {slides_dir}")
    return files


def build_pptx(files: list[Path], out_pptx: Path) -> None:
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W_IN)
    prs.slide_height = Inches(SLIDE_H_IN)
    blank_layout = prs.slide_layouts[6]

    for img_path in files:
        slide = prs.slides.add_slide(blank_layout)
        slide.shapes.add_picture(
            str(img_path),
            Inches(0),
            Inches(0),
            width=Inches(SLIDE_W_IN),
            height=Inches(SLIDE_H_IN),
        )
    out_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_pptx))


def build_pdf(files: list[Path], out_pdf: Path) -> None:
    rgb_pages: list[Image.Image] = []
    for img_path in files:
        with Image.open(img_path) as im:
            rgb_pages.append(im.convert("RGB"))
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    # 207.36 DPI maps 2765x1555 (2K 16:9) cleanly near 13.33x7.5 in
    dpi = rgb_pages[0].width / SLIDE_W_IN
    rgb_pages[0].save(
        str(out_pdf),
        "PDF",
        resolution=dpi,
        save_all=True,
        append_images=rgb_pages[1:],
    )
    for page in rgb_pages:
        page.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Package 2K slide images into full-bleed 16:9 PPTX and PDF.")
    parser.add_argument("--slides-dir", required=True, help="Folder containing ordered slide images (P01.jpg ... PNN.jpg)")
    parser.add_argument("--output-dir", required=True, help="Output directory for .pptx and .pdf")
    parser.add_argument("--name", default="xmu_sm_presentation", help="Base filename without extension")
    parser.add_argument("--no-pdf", action="store_true", help="Skip PDF generation")
    args = parser.parse_args()

    files = collect_slides(Path(args.slides_dir).resolve())
    out_dir = Path(args.output_dir).resolve()
    out_pptx = out_dir / f"{args.name}.pptx"
    build_pptx(files, out_pptx)
    print(f"PPTX: {out_pptx} ({out_pptx.stat().st_size / 1024:.1f} KB, {len(files)} slides)")

    if not args.no_pdf:
        out_pdf = out_dir / f"{args.name}.pdf"
        build_pdf(files, out_pdf)
        print(f"PDF : {out_pdf} ({out_pdf.stat().st_size / 1024:.1f} KB, {len(files)} pages)")


if __name__ == "__main__":
    main()

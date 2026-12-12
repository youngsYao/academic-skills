#!/usr/bin/env python3
"""Batch 2K slide image generator using Google AI Studio gemini-nano-banana-3.

Core image-generation helper for `xmu-sm-academic-ppt`.
Reads GEMINI_API_KEY strictly from the environment, sends dual style-lock references
(P01 Cover + P02 Body Master) plus any page-specific inserted figures/screenshots as
Reference Image 3+, auto-retries transient 429/503 errors, and prints an exact call
count and usageMetadata cost report at completion.
"""

from __future__ import annotations

import base64
import io
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from PIL import Image

MODEL = "gemini-nano-banana-3"
ENDPOINT = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
PRICE_PER_2K_IMG_USD = 0.0504
PRICE_INPUT_PER_1M_USD = 1.50


def load_image_part(path: Path) -> dict:
    mime, _ = mimetypes.guess_type(str(path))
    if not mime:
        mime = "image/jpeg" if path.suffix.lower() in {".jpg", ".jpeg"} else "image/png"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return {"inlineData": {"mimeType": mime, "data": b64}}


def run_job(
    prompt: str,
    ref_images: list[Path],
    output_path: Path,
    aspect_ratio: str = "16:9",
    image_size: str = "2K",
    max_retries: int = 4,
) -> dict:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY environment variable.")

    parts = [load_image_part(p) for p in ref_images]
    parts.append({"text": prompt})
    payload = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"],
            "imageConfig": {"aspectRatio": aspect_ratio, "imageSize": image_size},
        },
    }
    body = json.dumps(payload).encode("utf-8")

    last_err = None
    for attempt in range(1, max_retries + 1):
        req = urllib.request.Request(
            f"{ENDPOINT}?key={api_key}",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=150) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_text = e.read().decode("utf-8", errors="replace")[:400]
            last_err = f"HTTP {e.code}: {err_text}"
            if e.code in {429, 500, 502, 503, 504} and attempt < max_retries:
                wait = 4 * attempt
                print(f"[{output_path.name}] {last_err} -> retrying in {wait}s...", flush=True)
                time.sleep(wait)
                continue
            raise RuntimeError(last_err) from e
        except Exception as e:
            last_err = str(e)
            if attempt < max_retries:
                wait = 4 * attempt
                print(f"[{output_path.name}] {last_err} -> retrying in {wait}s...", flush=True)
                time.sleep(wait)
                continue
            raise

        img_bytes = None
        for part in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
            if "inlineData" in part:
                img_bytes = base64.b64decode(part["inlineData"]["data"])
                break
        if not img_bytes:
            raise RuntimeError(f"No image returned for {output_path.name}")

        output_path.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(io.BytesIO(img_bytes))
        if output_path.suffix.lower() in {".jpg", ".jpeg"}:
            im.convert("RGB").save(output_path, "JPEG", quality=95, subsampling=0)
        else:
            im.save(output_path, "PNG")

        usage = data.get("usageMetadata", {})
        print(
            f"OK {output_path.name} ({im.size[0]}x{im.size[1]}, promptTokens={usage.get('promptTokenCount', '?')})",
            flush=True,
        )
        return usage

    raise RuntimeError(f"Failed after {max_retries} retries: {last_err}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: GEMINI_API_KEY=... python3 generate_slides_nb3.py <jobs.json>")
        sys.exit(1)
    jobs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    total_prompt_tokens = 0
    for job in jobs:
        usage = run_job(
            prompt=job["prompt"],
            ref_images=[Path(p) for p in job.get("refs", [])],
            output_path=Path(job["output"]),
            aspect_ratio=job.get("aspect_ratio", "16:9"),
            image_size=job.get("image_size", "2K"),
        )
        total_prompt_tokens += int(usage.get("promptTokenCount", 0))

    n = len(jobs)
    est_usd = n * PRICE_PER_2K_IMG_USD + (total_prompt_tokens / 1_000_000) * PRICE_INPUT_PER_1M_USD
    print(f"Summary: {n} slides generated | {total_prompt_tokens} prompt tokens | est. ${est_usd:.4f} USD")


if __name__ == "__main__":
    main()

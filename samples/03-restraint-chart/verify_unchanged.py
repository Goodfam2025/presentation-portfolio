#!/usr/bin/env python3
"""Prove the claim in the change log: the chart was not touched.

Crops the chart region out of both rendered slides and asserts the pixels are
identical. If someone later "improves" the chart while leaving this claim in
place, this fails.

Requires the rendered PNGs. Rebuild them with:

    .venv/bin/python build.py
    soffice --headless --convert-to png --outdir samples/03-restraint-chart \\
        samples/03-restraint-chart/*.pptx
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent

# The chart occupies this fraction of the slide. Generous margins so a stray
# pixel outside the plot area cannot produce a false PASS.
REGION = (0.05, 0.26, 0.66, 0.76)


def crop(path: Path) -> Image.Image:
    img = Image.open(path).convert("RGB")
    w, h = img.size
    box = (
        int(REGION[0] * w),
        int(REGION[1] * h),
        int(REGION[2] * w),
        int(REGION[3] * h),
    )
    return img.crop(box)


def main() -> int:
    before = HERE / "before.png"
    after = HERE / "after.png"
    for p in (before, after):
        if not p.exists():
            print(f"missing render: {p.name} — see the instructions in this file")
            return 1

    cb, ca = crop(before), crop(after)
    if cb.size != ca.size:
        print(f"FAIL — crop sizes differ: {cb.size} vs {ca.size}")
        return 1

    diff = ImageChops.difference(cb, ca)
    bbox = diff.getbbox()
    if bbox is not None:
        print(f"FAIL — chart region differs at {bbox}; the change log's claim is now false")
        return 1

    print(f"PASS — chart region is pixel-identical across {cb.size[0]}x{cb.size[1]} px")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

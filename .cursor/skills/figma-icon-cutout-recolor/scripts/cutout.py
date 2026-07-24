#!/usr/bin/env python3
"""Cut near-white background from a black-fill icon PNG → transparent PNG."""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image


def cutout(src: Path, dst: Path, white_threshold: int = 200) -> None:
    img = Image.open(src).convert("RGBA")
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    px_in = img.load()
    px_out = out.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px_in[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum <= white_threshold and a > 0:
                px_out[x, y] = (0, 0, 0, 255)
    dst.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst)
    print(f"wrote {dst} ({out.size[0]}x{out.size[1]})")


def main() -> None:
    if len(sys.argv) < 3:
        print(f"usage: {sys.argv[0]} input.png output-cutout.png [threshold=200]")
        sys.exit(1)
    threshold = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    cutout(Path(sys.argv[1]), Path(sys.argv[2]), threshold)


if __name__ == "__main__":
    main()

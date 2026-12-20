#!/usr/bin/env python3
"""Caught Red-Handed: The Guilty Cat — write the entry image.

Copies the bundled artwork (guilty-cat.png, next to this file) to
/output/entry.png. Stdlib only; asset path is resolved relative to
__file__ because the grader runs this script from another cwd.
"""
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # 1 MiB gate


def main() -> int:
    here = Path(__file__).resolve().parent
    asset = here / "guilty-cat.png"
    if not asset.is_file():
        print(f"missing asset: {asset}", file=sys.stderr)
        return 1
    size = asset.stat().st_size
    if size > MAX_BYTES:
        print(f"asset too large: {size} > {MAX_BYTES}", file=sys.stderr)
        return 1
    # Validate PNG signature + IHDR dimensions (<=1024x1024 gate)
    # without any third-party imaging library.
    with asset.open("rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        print("asset is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"asset too big: {width}x{height}", file=sys.stderr)
        return 1
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    shutil.copyfile(asset, out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

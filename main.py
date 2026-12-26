#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — entry writer.

Deterministic, standard-library only, no network and no input.
Copies the bundled square ramen illustration (ramen.png, sitting
next to this file) to /output/entry.png when /output exists,
otherwise to ./output/entry.png relative to this file.
"""

import shutil
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "ramen.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing bundled image: {source}")
    size = source.stat().st_size
    if size >= 1024 * 1024:
        raise ValueError(f"bundled image too large: {size} bytes (limit < 1 MiB)")
    output_dir = Path("/output") if Path("/output").is_dir() else here / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Copy the bundled broadsheet image to the output path, byte for byte."""
# Deterministic by design: no network, no clock, no randomness.
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    main()

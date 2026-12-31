#!/usr/bin/env python3
"""Run Wet Pixels from the source checkout or its portable ZIP."""

import sys
from pathlib import Path


def main():
    sys.dont_write_bytecode = True
    if sys.version_info < (3, 10):
        sys.exit("Wet Pixels needs Python 3.10 or later.")
    source = Path(__file__).resolve().parent
    if not (source / "wet_pixels" / "cli.py").is_file():
        source = source / "skills" / "pixel" / "scripts"
    sys.path.insert(0, str(source))
    try:
        from wet_pixels.cli import main as launch
    except ModuleNotFoundError as error:
        if error.name != "PIL":
            raise
        sys.exit(
            'Wet Pixels needs Pillow. In your Python environment run python -m pip install "Pillow>=10"'
        )

    return launch()


if __name__ == "__main__":
    raise SystemExit(main())

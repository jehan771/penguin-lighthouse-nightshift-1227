#!/usr/bin/env python3
"""The Penguin on the Night Shift.

Writes one 1024x1024 PNG image to /output/entry.png: a sleepy penguin
working the night shift alone at a small lighthouse, cranking the lamp
with one flipper and holding coffee with the other while sleepy sailboats
follow the warm beam home.

Standard library only. The image asset (entry.png) sits next to this file;
its bytes are copied verbatim, so the output is fully deterministic.
For local testing the output path may be overridden with argv[1] or the
ENTRY_OUTPUT environment variable; the default is /output/entry.png.
"""

import os
import shutil
import sys
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "entry.png"
DEFAULT_OUTPUT = Path("/output/entry.png")


def resolve_output(argv):
    """Return the output path: argv[1], else $ENTRY_OUTPUT, else default."""
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    env = os.environ.get("ENTRY_OUTPUT")
    if env:
        return Path(env)
    return DEFAULT_OUTPUT


def main(argv=None):
    argv = sys.argv if argv is None else argv
    output = resolve_output(argv)
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ASSET, output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

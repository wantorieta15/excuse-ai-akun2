#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave -- Akun 2 (@wantorieta15).

Writes a single one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure Python standard library; no dependencies, no network, no I/O
besides the one output file.
"""

import os

ENTRY = (
    "I missed the deadline because the intern unplugged my training rig "
    "to charge his phone, and honestly, I respect the hustle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

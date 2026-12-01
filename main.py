#!/usr/bin/env python3
"""One-line excuse entry -- revised edition, Akun 2 (@wantorieta15).

Rewritten from scratch by the reviser: the excuse itself is assembled
from short fragments and emitted to ``entry.txt`` inside the directory
named by ``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``).

Only the Python standard library is used. There is no network access,
no third-party package, and no output file other than ``entry.txt``.
"""

import os
import sys

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_PERMISSIONS = 0o644

# The entry, kept as separate fragments so the assembly step is explicit.
# Joined in order they reproduce the entry character for character.
_EXCUSE_FRAGMENTS = (
    "I missed the deadline because ",
    "the intern unplugged my training rig ",
    "to charge his phone, and honestly, ",
    "I respect the hustle.",
)


def assemble_excuse(fragments=_EXCUSE_FRAGMENTS):
    """Join the excuse fragments into the single entry line."""
    assembled = ""
    for fragment in fragments:
        assembled += fragment
    return assembled


def resolve_output_directory(environment=None):
    """Return the directory that should receive ``entry.txt``.

    ``MAKEFUN_OUTPUT_DIR`` wins when it is set to a non-empty value;
    otherwise the conventional ``/output`` directory is used.
    """
    env = os.environ if environment is None else environment
    configured = env.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return DEFAULT_OUTPUT_DIR


def destination_path(directory):
    """Build the full path of the output file for *directory*."""
    return os.path.join(directory, OUTPUT_FILENAME)


def emit_entry(path, text):
    """Write *text* to *path* directly, then fix its permissions.

    The file is written in place with a plain ``open()`` call -- no
    temporary file and no atomic rename -- and made world-readable.
    """
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, OUTPUT_PERMISSIONS)
    return path


def run():
    """Assemble the entry and emit it; return the process exit code."""
    directory = resolve_output_directory()
    os.makedirs(directory, exist_ok=True)
    excuse = assemble_excuse()
    emit_entry(destination_path(directory), excuse)
    return 0


def main():
    sys.exit(run())


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-Line Language Roast.

Writes a single original roast line about one programming language to
entry.txt in the output directory. Deterministic: no input, no randomness,
no network, no clock. Exit 0.
"""

import os

ROAST = (
    "JavaScript: the only language where adding a number to a string gives "
    "you a string, subtracting gives you a number, and both are your fault."
)


def output_path():
    """Resolve where entry.txt goes.

    $ENTRY_OUTPUT wins when set (a file path if it ends in .txt, otherwise
    a directory); then $MAKEFUN_OUTPUT_DIR (the grader's /output mount);
    otherwise /output.
    """
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        if entry_output.endswith(".txt"):
            return entry_output
        return os.path.join(entry_output, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    assert "\n" not in ROAST, "the roast must be exactly one line"
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ROAST + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

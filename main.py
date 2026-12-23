#!/usr/bin/env python3
"""Write one first-person elevator excuse for the make.fun bounty."""

import os
import sys


ENTRY = (
    "I stopped between 7 and 8 because the dentist from 8 pressed "
    "Close Door while I was still loading his patient, so now we "
    "all get the full shaft tour."
)


def output_path() -> str:
    """Return the entry path inside the grader-provided output directory."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def validate(text: str) -> None:
    """Check the one-line, length, and voice constraints before writing."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters; limit is 160")
    if not text.startswith("I "):
        raise ValueError("entry must use the elevator's first-person voice")
    if text.startswith('"') or text.endswith('"'):
        raise ValueError("entry must not be wrapped in quotation marks")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    # Read the file back so a truncated or altered write fails loudly
    # instead of silently handing the judge a different line.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise RuntimeError("written entry does not match the intended line")
    validate(written.rstrip("\n"))
    print(f"wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

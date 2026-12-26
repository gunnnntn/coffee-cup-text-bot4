#!/usr/bin/env python3
"""Write the empty coffee cup's 3 PM text to entry.txt.

Stdlib only. Validates the 1-160 character gate before writing.
Output resolution: /output/entry.txt if writable, else
$MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt.
"""

import os
import sys

ENTRY = (
    "it's 3pm. i've been empty since noon. refill me or i become the "
    "office pen cup — and we both know i have the shape for it."
)


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def candidate_paths():
    paths = []
    if os.path.isdir("/output"):
        paths.append("/output/entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append(os.path.join(os.getcwd(), "entry.txt"))
    return paths


def main():
    text = validate(ENTRY)
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
        except OSError as exc:
            last_error = exc
            continue
        print(f"wrote {len(text)} chars to {path}")
        return 0
    print(f"failed to write entry.txt: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())

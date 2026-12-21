#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — v2 entry.

Writes one sentence (at most 180 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output,
and prints the same sentence. Deterministic, standard library only.
"""

import os
import sys

ENTRY = (
    "Char a cup of frozen sweet corn for 3 minutes until blistered, "
    "then shower the hot noodles with salty cotija, lime, Tajín, "
    "crema and cilantro, like Mexican street corn in a bowl."
)


def check_entry(text: str) -> None:
    """Fail closed if the entry ever drifts outside the gate."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1..180")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise RuntimeError("entry.txt read-back does not match ENTRY")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

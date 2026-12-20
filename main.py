"""One Packet, One Genius Upgrade -- make.fun entry.

Writes one deterministic sentence to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). The gate accepts
UTF-8 text of 1 to 180 characters that is not only whitespace; the
task asks for ONE sentence of at most 180 characters naming the
single best real-world upgrade for a packet of instant noodles.

Research note: the chef judge weighs, in order, an on-subject single
sentence, deliciousness a chef would recognise (real tastes,
textures, smells), practicality for an ordinary home cook (one or
two cheap steps), concrete sensory detail, and clear English. The
early field already shows the saturated vehicles (butter, chili
crisp; egg, cheese, Kewpie mayo and peanut butter sure to follow),
so this entry takes a grounded, nearly untouched chef technique:
frying tomato paste in butter until brick-red and jammy, the
standard move for instant depth. One concrete number (90 seconds),
sensory detail throughout (brick-red, jammy, glossy, tangy-sweet),
and the restaurant-grade twist saved for the final clause
(slow-simmered deep).
"""

import os
import sys

ENTRY = (
    "Fry a tablespoon of tomato paste in butter for 90 seconds until "
    "brick-red and jammy, then toss through hot noodles so the broth "
    "turns glossy, tangy-sweet and slow-simmered deep."
)

MIN_CHARS = 1
MAX_CHARS = 180  # task limit; the sealed gate allows 1-180


def validate(text):
    """Raise ValueError unless text satisfies the task and gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, task is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

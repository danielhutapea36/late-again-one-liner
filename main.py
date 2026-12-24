"""Late Again: The One-Line Excuse Contest.

A tiny deterministic program: it writes one original one-line excuse
for being late to /output/entry.txt. Stdlib only, no network, no
randomness, so every run produces the exact same bytes.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my alarm worked, traffic was fine, "
    "but my bed held a vote this morning and I lost 1-0."
)

# The gate: /output/entry.txt must hold UTF-8 text of 1 to 159
# characters, not only whitespace, on exactly one line.
MIN_CHARS = 1
MAX_CHARS = 159

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def validate(text):
    """Refuse anything the gate would refuse, before writing."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line with no surrounding space")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")


def main():
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

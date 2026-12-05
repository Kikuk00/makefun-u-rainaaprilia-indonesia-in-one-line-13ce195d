"""Indonesia in One Line — make.fun entry.

Writes a single line promoting Indonesia to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, no network,
no randomness, Python 3.13 standard library only.
"""

import os

LINE = (
    "Sunrise over Mount Batur, rendang still steaming on a banana leaf, "
    "gamelan drifting through the rice terraces \u2014 Indonesia isn't a trip, "
    "it's the place your camera roll finally tells the truth about."
)


def validate(text: str) -> None:
    """Check the entry line against the competition gate."""
    if not (1 <= len(text) <= 280):
        raise ValueError(f"line must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")
    for ch in text:
        # No control characters at all: a clean single line of visible text.
        if ord(ch) < 0x20:
            raise ValueError(f"control character U+{ord(ch):04X} in line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write((LINE + "\n").encode("utf-8"))
    # Re-read the written file and re-validate what actually landed on disk.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if not text.endswith("\n") or text.count("\n") != 1:
        raise ValueError("entry.txt must end with exactly one trailing newline")
    validate(text[:-1])


if __name__ == "__main__":
    main()

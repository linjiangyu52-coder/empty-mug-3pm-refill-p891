"""Empty Mug, 3 PM: The Refill Text - entry for make.fun.

Writes one witty text message (1 to 159 characters) that an empty
desk coffee mug would send its owner at 3 PM, begging for an
afternoon refill, to /output/entry.txt.
"""

import os
import sys

# The mug's 3 PM text: a little desperate, a little dramatic, and
# holding one small piece of office blackmail over its owner.
TEXT = (
    "Day 214 of holding your coffee, and at 3 PM I'm empty while the "
    "keyboard gets crumbs. One refill and I won't tell anyone about "
    "the 2 PM nap."
)

MAX_CHARS = 159
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the text unchanged, or fail loudly if it breaks the gate."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    text.encode("utf-8")  # must be valid UTF-8 for the scorer
    return text


def write_entry(path: str = OUTPUT_PATH) -> str:
    text = validate(TEXT)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return text


def main(argv: list[str]) -> int:
    path = argv[1] if len(argv) > 1 else OUTPUT_PATH
    text = write_entry(path)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

"""Write Grandma's funniest one-line text to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 120 characters that is
not only white space. This program validates that shape before writing,
so a future edit to the line cannot silently produce an invalid entry.
"""

import os
from pathlib import Path

# A grandma text, not a stand-up setup: a small phone mishap, an absurd
# consequence she reports quite calmly, and then the real agenda, soup.
LINE = (
    "I liked your photo 47 times, so Facebook says we're engaged. "
    "Soup Sunday to break it off gently. Love, Grandma xx"
)

MAX_CHARACTERS = 120


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; the limit is {MAX_CHARACTERS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must have no stray or doubled spaces")
    if any(ord(character) < 32 for character in line):
        raise ValueError("entry must not contain control characters")


def main() -> None:
    validate(LINE)
    # ENTRY_OUTPUT exists only so the gate can be mirrored locally
    # without touching /output; the grader runs with no override.
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

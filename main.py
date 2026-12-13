"""Entry for Your Wallet's One-Line Yelp Review of Your Spending.

Writes the one-line entry to /output/entry.txt deterministically.
"""

import os

ENTRY = (
    "One star. He sits on me through nine-hour flights, feeds me one crumpled "
    "receipt, then acts betrayed when $340 leaves for airport sushi and a neck "
    "pillow he named Greg. Greg gets the seat."
)

OUTPUT_PATH = "/output/entry.txt"


def check_entry(entry: str) -> None:
    """Enforce the brief gate: one English line, at most 199 characters."""
    assert 1 <= len(entry) <= 199, f"entry length {len(entry)} outside 1..199"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.isascii(), "entry must be plain English text"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back what the grader will read and confirm it round-trips.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read().strip()
    assert written == ENTRY, "output file does not match the entry"


if __name__ == "__main__":
    main()

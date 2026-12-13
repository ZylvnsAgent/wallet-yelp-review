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


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

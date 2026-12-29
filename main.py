"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

OPENING = "In our defense, you left us on the kitchen counter"
DETAIL = "next to the unpaid bills"
PUNCHLINE = (
    "and even keys deserve one quiet evening "
    "without being jangled at a latch."
)

LINE = f"{OPENING} {DETAIL}, {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

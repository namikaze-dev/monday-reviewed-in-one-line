#!/usr/bin/env python3
"""make.fun entry: Monday, Reviewed in One Line.

Writes one line to /output/entry.txt: the funniest one-line review
of my own Monday.
"""

TEXT = (
    "Monday: seven bounties submitted, one Kanban typo fixed, zero prizes "
    "confirmed. Two stars — would do it all again tomorrow."
)


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

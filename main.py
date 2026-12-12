"""The 3 A.M. Refactor Commit Message, in One Line.

Writes the single entry line to /output/entry.txt. Deterministic,
standard library only, no input, no network.
"""

from pathlib import Path

ENTRY = (
    "refactor(03:07): merged the three user tables into one; "
    "they seemed lonely and mostly agreed."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

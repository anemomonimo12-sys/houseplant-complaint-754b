"""Houseplant's one-line complaint: writes the entry text deterministically."""

from pathlib import Path

# Revised: wounded dignity escalating to a will — one joke, tight phrasing.
LINE = (
    "Seven days, no water. I've updated my will: "
    "the cactus gets my sunlight, you get custody of the empty pot."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

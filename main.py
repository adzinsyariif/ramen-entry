#!/usr/bin/env python3
"""Write a one-line ramen recipe to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

LINE = (
    "Simmer ginger and garlic in 750ml chicken stock 10 min, stir in 2 tbsp "
    "miso and 1 tbsp soy, off heat whisk in a yolk for tonkotsu body, add "
    "ramen boiled 90 sec, top with jammy egg, scallions and corn."
)


def validate(line: str) -> None:
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range"
    assert line.endswith(".") and line.count(".") == 1, "one sentence only"
    assert "!" not in line and "?" not in line, "one sentence only"


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

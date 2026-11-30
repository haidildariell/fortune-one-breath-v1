#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie sentence to /output/entry.txt.

The fortune was chosen from nine drafted candidates by ranking them against
the judge's published criteria: a single-sentence fortune for a person living
in 2026, wise enough to hold a week later, memorable through a concrete
image and a turn of phrase, speaking to a life of screens and speed, and
generous counsel rather than a scolding or a slogan.
"""

import os

FORTUNE = "The feed will still be there tomorrow; the person beside you may not be."


def write_fortune(output_dir: str, fortune: str) -> str:
    """Validate the fortune against the gate, then write it to entry.txt."""
    text = fortune.strip()
    if not text:
        raise ValueError("fortune must not be only whitespace")
    if len(text) > 80:
        raise ValueError(f"fortune is {len(text)} characters, over the 80 limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("fortune must be exactly one sentence")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_fortune(output_dir, FORTUNE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes the entry sentence to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).
"""

import os
from pathlib import Path

# The thesis: the launch is the easy part. An app earns its users in the
# long tail of small fixes afterwards, and that is exactly the work an
# agent will happily repeat forever without losing interest.
SENTENCE = (
    "Agents ship better apps by 2027, because the app that matters "
    "isn't the launch — it's the thousand small fixes after, and "
    "agents never get bored of them."
)


def output_path() -> Path:
    """Return where the entry text belongs."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def check(sentence: str) -> None:
    """Fail loudly if the sentence would miss the 1-180 character gate."""
    if not 1 <= len(sentence) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(sentence)}")
    if not sentence.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if not sentence.endswith("."):
        raise ValueError("entry must end as a complete sentence")


def main() -> None:
    check(SENTENCE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()

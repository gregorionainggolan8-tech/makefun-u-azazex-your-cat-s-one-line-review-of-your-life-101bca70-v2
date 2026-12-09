#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's life
choices -- to /output/entry.txt. Deterministic: the same line every run.
Standard library only, no network calls at runtime.
The joke mechanism: the first two clauses set up the human's sacrifice
(the career, the hours, the money), and the closing review-format verdict
("Two stars. Would not re-adopt.") reframes the whole sentence as a
customer review -- the laugh lands on the last words, where the sentence
chooses to stop. The cat judges its human by the only metric it respects:
the food bowl.
"""

from pathlib import Path

REVIEW = (
    "He works twelve hours a day to buy the food I refuse to eat, "
    "then wonders why I stare at him like he's the disappointment. "
    "Two stars. Would not re-adopt."
)


def main() -> None:
    text = REVIEW
    assert 1 <= len(text) <= 199, f"review must be 1-199 chars, got {len(text)}"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

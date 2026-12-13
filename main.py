#!/usr/bin/env python3
"""Write one Yelp-style review from a game character about their player.

Deterministic and standard-library only: the same review is written on
every run, with a trailing newline, to ``entry.txt`` in the output
directory named by ``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``).
"""

import os
from pathlib import Path

# The joke escalates by venue: solemn occasions, same airborne hero.
# The exact hop count makes the habit feel logged, not merely alleged.
REVIEW = (
    "★☆☆☆☆ I saved the kingdom, but he bunny-hopped me 9,412 times—"
    "through a funeral, two weddings and my coronation—because walking "
    "felt slow. Ambience: airborne, dignity unavailable. Would not return."
)


def main() -> None:
    """Validate the review and write it as a single line."""
    # Gate: one English line, 1-199 characters, not only whitespace.
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    assert REVIEW.strip(), "review must not be only whitespace"
    assert "\n" not in REVIEW and "\r" not in REVIEW

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(REVIEW + "\n", encoding="utf-8")
    output_file.chmod(0o644)


if __name__ == "__main__":
    main()

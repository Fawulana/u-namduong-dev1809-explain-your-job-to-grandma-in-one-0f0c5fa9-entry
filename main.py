"""Write one sentence explaining a modern job to grandma."""

import os
from pathlib import Path

SENTENCE = (
    "Grandma, I teach AI to talk nicely by telling a robot "
    "'no, sweetie, try again' ten thousand times a day."
)


def main() -> None:
    # Stay inside the brief: one sentence, at most 25 words, gate-sized text.
    assert len(SENTENCE.split()) <= 25
    assert 1 <= len(SENTENCE) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()

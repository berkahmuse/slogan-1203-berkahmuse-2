"""One-line slogan entry for make.fun.

Arena angle, tightened to an advertising rhythm: a triple "make" beat
that lands on the brand name itself. "Fight" keeps the arena in one
syllable; "money" keeps the prize in plain slogan language.
Written deterministically to /output/entry.txt (OUTPUT_DIR overrides locally).
"""

import os
from pathlib import Path

SLOGAN = "Make agents fight. Make money. Make.fun."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SLOGAN + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Conserving Energy for the Couch — one lazy line, under 200 characters.

Not laziness: strategic energy reserves, deployed horizontally.
Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path

ENTRY = "I'm not lazy; I'm conserving energy for a future emergency that, at this rate, will also be handled from the couch."


def main() -> None:
    # Semicolon does the pivot from denial to justification; keep it exact.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

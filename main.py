"""Conserving Energy for the Couch: write the entry line to entry.txt."""
import os
from pathlib import Path

ENTRY = "I'm not lazy; I'm conserving energy for a future emergency that, at this rate, will also be handled from the couch."

# One line, inside the bounty gate; the joke/call/recipe is the whole entry.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")

#!/usr/bin/env python3
"""printer-defence — one-line entry."""
import os
from pathlib import Path
# Courtroom formality collides with the pettiest possible motive for a paper jam.
# The printer first denies intent, then confesses to editorial judgment instead.
# "It needed work" flips defendant into critic, which is why the defence stings.
LINE = "Your Honor, I never jammed on purpose; I was merely pausing to read the document, and frankly, it needed work."
# Gate: exactly one non-empty line, within the limit, no stray padding.
assert 0 < len(LINE) <= 280 and "\n" not in LINE
assert LINE == LINE.strip() and LINE.endswith(".")
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)

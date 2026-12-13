"""Write the bounty entry one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, LF)."""

import os
from pathlib import Path

LINE = (
    "I've survived three 'no-spend months' and one zipper surgery, and this "
    "week she paid 11.99 for a meditation app she never opened. Namaste, I'm empty."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8", newline="\n")

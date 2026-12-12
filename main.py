"""Entry: splitting one huge function just gives the pieces meetings to hold."""

import os

ENTRY = "refactor: split the 2,000-line function into twelve smaller ones; they now hold meetings."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

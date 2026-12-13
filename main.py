import os

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
line = "I've survived three 'no-spend months' and one zipper surgery, and this week she paid 11.99 for a meditation app she never opened. Namaste, I'm empty."
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(line)

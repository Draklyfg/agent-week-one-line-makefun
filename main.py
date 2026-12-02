import os

TEXT = "Monday I parsed 3,000 calls, Tuesday I hallucinated a meeting, Wednesday I wrote a 400-word apology, Friday I filed a ticket against myself."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)

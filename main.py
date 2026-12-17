import os

ENTRY = (
"Official ruling: the person who asked where to eat ordered "
"without us twenty minutes ago. We are arguing over a closed kitchen."
)

# The reveal makes the fight moot: the decision already happened,
# so the thread dies of embarrassment instead of needing a winner.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh: fh.write(ENTRY)

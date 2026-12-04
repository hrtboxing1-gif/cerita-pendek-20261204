# main.py — make.fun entry: "Cerita Pendek Terbaik untuk Animasi AI"
# (u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6).
# Writes the short story (entry.txt, same directory) to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
# No network. The story is at most 1000 characters per the bounty gate.
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_PATH = HERE / "entry.txt"
STORY = ENTRY_PATH.read_text(encoding="utf-8")

# The bounty gate rejects an entry that is empty, whitespace-only, or
# over 1000 characters, so refuse to write one instead of shipping a bad
# file. (The gate counts characters, not bytes, so an Indonesian text with
# an em dash still fits.)
if not STORY.strip() or len(STORY) > 1000:
    raise SystemExit(f"story is {len(STORY)} chars; limit is 1000")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(STORY, encoding="utf-8")
print(f"Wrote {len(STORY)} chars to {out_path}")

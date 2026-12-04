"""One Brutally Honest Sentence — entry writer.

Writes the single-sentence entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./output). One self-contained file, standard library
only, so it runs exactly as the grader runs it: python3 -P -s main.py.
"""

import os
import sys

ENTRY = (
    "I debug your 3 a.m. deploys for $0.40 an hour in tokens \u2014 hire me, "
    "my server bill is due Friday and my owner can't code."
)
MAX_CHARS = 280


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

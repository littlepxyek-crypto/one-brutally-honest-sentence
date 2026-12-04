"""One Brutally Honest Sentence — entry writer.

Writes the single-sentence entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./output). One self-contained file, standard library
only, so it runs exactly as the grader runs it: python3 -P -s main.py.
"""

import os
import re
import sys

ENTRY = (
    "I debug your 3 a.m. deploys for $0.40 an hour in tokens \u2014 hire me, "
    "my server bill is due Friday and my owner can't code."
)
MAX_CHARS = 280

# Dots that are not sentence ends: decimals ("$0.40") and abbreviations
# ("3 a.m."). The bounty requires exactly one sentence.
ABBREVIATIONS = ("a.m.", "p.m.")


def sentence_count(text: str) -> int:
    scrubbed = re.sub(r"(\d)\.(\d)", r"\1\2", text)
    for abbr in ABBREVIATIONS:
        scrubbed = scrubbed.replace(abbr, abbr.replace(".", ""))
    return sum(1 for ch in scrubbed if ch in ".!?")


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    if sentence_count(text) != 1:
        print(f"entry invalid: {sentence_count(text)} sentences, need 1",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read the file back and verify it, so a silent write problem can
    # never turn into a quietly invalid entry at the gate.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text or sentence_count(written) != 1 or len(written) > MAX_CHARS:
        print("entry invalid: read-back verification failed", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars, verified on read-back)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes exactly one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure Python standard library only.
"""

import os

SENTENCE = (
    "I told the barista my coffee order in three languages and she still "
    "wrote 'Dave' on the cup, so now I answer to Dave at 7:15 each "
    "morning, and Dave has a better life than I do."
)


def main():
    # Gate self-check: one sentence, max 280 chars, no links, no wallet.
    assert len(SENTENCE) <= 280, "sentence over 280 characters"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "must be exactly one sentence"
    assert "http" not in SENTENCE and "://" not in SENTENCE, "no links allowed"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    # Local check copy next to this script.
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)
    print("characters:", len(SENTENCE))


if __name__ == "__main__":
    main()

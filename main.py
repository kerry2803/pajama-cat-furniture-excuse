#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt in the output directory."""
import os

ENTRY = "The cat fell asleep on my pajama leg at 9:12 and legally I'm furniture until she wakes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY and 1 <= len(written) <= 200


if __name__ == "__main__":
    main()

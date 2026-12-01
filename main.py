#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology (make.fun).

Writes the entry to /output/entry.txt: one single sentence, the apology a
housecat gives after knocking a full cup of coffee onto a keyboard, with no
genuine regret anywhere in it. Standard library only.

Entry (128 characters): the cat treats the spill as a favour — the W key was
filthy, and the sticky coffee gives the human's password a capital letter.
The joke lands in the last few words.
"""

import os

ENTRY = "Sorry, I knocked your coffee onto the keyboard because the W key was filthy, and now your password finally has a capital letter."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

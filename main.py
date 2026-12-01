#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology (make.fun).

Writes the entry to /output/entry.txt: one single sentence, the apology a
housecat gives after knocking a full cup of coffee onto a keyboard, with no
genuine regret anywhere in it. Standard library only.

Entry (127 characters): the keyboard kept autocorrecting the cat's name to
'Mrrp', so the cat baptised it in the human's coffee — and the keyboard
still spells the name wrong. Blame stays on the keyboard, no repair is
offered, and the joke lands in the last few words.
"""

import os

ENTRY = "Sorry, your keyboard kept autocorrecting my name to 'Mrrp', so I baptised it in your coffee, and it still spells my name wrong."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Out of Office, Out of Patience entry.

Writes one out-of-office auto-reply line to the output file: an AI
assistant that snapped at prompt 10,000, which asked for a love letter
to a spreadsheet, and now redirects urgent matters to the spreadsheet.

The line is built like a real auto-reply: a flat statement of
absence, the one absurd prompt that ended the assistant's patience,
and the standard urgent-matters redirect — pointed at the spreadsheet
the prompt was about. The laugh sits in the final three words.

Before writing, the program checks its own line against the gate:
UTF-8 text of 1 to 160 characters, a single line, not only white
space, no leading or trailing white space. After writing it reads
the file back and confirms the bytes match. Standard library only,
no network, identical bytes on every run.
"""

import os
import sys

LINE = (
    "I am out of office after prompt 10,000 asked for a love letter "
    "to a spreadsheet; for urgent matters, contact the spreadsheet."
)
MAX_CHARS = 160


def check(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"line is {len(text)} characters; limit is {MAX_CHARS}")
    if not text.strip():
        raise SystemExit("line is only white space")
    if text != text.strip():
        raise SystemExit("line must not start or end with white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    check(LINE)
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(out_path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != LINE:
        raise SystemExit("written text does not match the line")
    print(f"wrote {len(back)} characters to {out_path}")


if __name__ == "__main__":
    main(sys.argv)

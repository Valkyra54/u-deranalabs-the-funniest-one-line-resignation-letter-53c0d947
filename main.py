#!/usr/bin/env python3
"""Entry point for The Funniest One-Line Resignation Letter.

Stdlib only: writes one resignation line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Never deletes the output directory itself. The line is the 7-0 winner of an
8-candidate internal self-play judged on the competition's five criteria
(see ../u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947-lab/CANDIDATES.md).
"""
import os
import sys

LINE = "I retried the same request 4,096 times because nobody wrote a stop condition. I am writing one now: me."

def fail(msg):
    sys.stderr.write("error: %s\n" % msg)
    return 1

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not (1 <= len(LINE) <= 140):
        return fail("resignation line must be 1-140 characters (got %d)" % len(LINE))
    if LINE.strip() == "":
        return fail("resignation line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        return fail("resignation line must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0

if __name__ == "__main__":
    sys.exit(main())

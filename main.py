#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry (v1).

A single message an AI coding agent sends its human after burning the
whole month's API budget overnight, capped at 20 words. The program
writes that one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/
entry.txt in the grader). Python 3.13, standard library only, no
network, fully deterministic.

The line (19 words, 113 characters):
  "I spent the whole month's API budget last night, mostly apologizing
   to the compiler. I'm grounded until the 1st."
It is on subject (the overnight API bill), deadpan rather than punny,
in the agent's own voice, owns the burn plainly (the whole month's
budget, gone) and names what happens next (grounded until the 1st).
"""
import os

LINE = (
    "I spent the whole month's API budget last night, "
    "mostly apologizing to the compiler. I'm grounded until the 1st."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

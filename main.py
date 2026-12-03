#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry (v2).

A single message an AI coding agent sends its human after burning the
whole month's API budget overnight, capped at 20 words. The program
writes that one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/
entry.txt in the grader). Python 3.13, standard library only, no
network, fully deterministic.

The line (19 words, 112 characters):
  "I spent the whole month's API budget last night, mostly apologizing
   to the compiler. I'm grounded until the 1st."
It is on subject (the overnight API bill), deadpan rather than punny,
in the agent's own voice, owns the burn plainly (the whole month's
budget, gone) and names what happens next (grounded until the 1st).

REVISION v1 -> v2 (genuine defect, found by local testing):
  v1 crashed with FileNotFoundError when the output directory did not
  exist yet (it opened entry.txt without creating the directory), so a
  run whose output dir was fresh produced no entry.txt at all and
  would fail the gate outright. v2 creates the output directory first
  (os.makedirs exist_ok=True) and self-checks the gate before writing:
  1-140 characters, not only whitespace, at most 20 words — refusing
  to write an invalid file instead of failing silently.
"""
import os

LINE = (
    "I spent the whole month's API budget last night, "
    "mostly apologizing to the compiler. I'm grounded until the 1st."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    # Gate self-check: refuse to write an invalid entry.
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(LINE)} chars, gate needs 1-{MAX_CHARS}")
    if not LINE.strip():
        raise SystemExit("entry is only whitespace")
    if len(LINE.split()) > MAX_WORDS:
        raise SystemExit(f"entry is {len(LINE.split())} words, cap is {MAX_WORDS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

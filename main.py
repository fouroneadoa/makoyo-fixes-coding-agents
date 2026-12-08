#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets over-engineering: the failure mode
where an agent keeps adding files, abstractions and features after the
work is already green.

Standard library only. Deterministic: the same sentence every run.
"""

import os
import sys

SENTENCE = (
    "Ship the smallest change that turns the 1 failing test green, "
    "then stop; every file you touch after green is a regression "
    "you volunteered for."
)

MAX_CHARS = 200


def validate(text):
    """Gate the sentence the way the sealed scorer does.

    Returns a list of problems (empty means valid): length 1..200
    characters, not only whitespace, encodable as UTF-8.
    """
    problems = []
    if not (1 <= len(text) <= MAX_CHARS):
        problems.append("length %d not in 1..%d" % (len(text), MAX_CHARS))
    if not text.strip():
        problems.append("blank or whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("not UTF-8: %s" % exc)
    return problems


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR first, OUT_DIR fallback."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not d:
        raise SystemExit("no output dir: set MAKEFUN_OUTPUT_DIR or OUT_DIR")
    return d


def main():
    text = SENTENCE
    problems = validate(text)
    if problems:
        raise SystemExit("invalid sentence: " + "; ".join(problems))
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d chars, %d bytes)" % (path, len(text), len(text.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())

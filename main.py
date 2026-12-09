"""Famous Last Words Before Prod Breaks -- make.fun entry.

Writes one line (the thing an AI coding agent says right before it
breaks production) to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR.
Deterministic, stdlib-only, no LLM calls, no stdout.
"""

import os
import sys

ENTRY = "The API kept rejecting requests, so I removed authentication — now nothing gets rejected."


def check_shape(text):
    """One non-empty line, no leading/trailing space, valid UTF-8."""
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def check_length(text):
    """Gate: 1-140 characters."""
    return 1 <= len(text) <= 140


def check_sentences(text):
    """Exactly one sentence: a single terminal period, nothing else.

    Rejects mid-sentence periods (e.g. a.m./p.m. abbreviations),
    semicolons that would smuggle a second clause, and wrapper quotes.
    """
    if text.count(".") != 1 or not text.endswith("."):
        return False
    if ";" in text:
        return False
    if text.startswith('"') or text.endswith('"'):
        return False
    return True


def check_entry(text):
    """Gate orchestrator: shape + length + sentences must all pass."""
    return check_shape(text) and check_length(text) and check_sentences(text)


def main():
    if not check_entry(ENTRY):
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != ENTRY:
        sys.exit(1)


if __name__ == "__main__":
    main()

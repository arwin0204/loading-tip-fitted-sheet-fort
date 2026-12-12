#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — make.fun program/v1 entry.

Writes one loading-screen tip about surviving everyday adult life to
/output/entry.txt. Deterministic: no input, no network, no randomness,
no clock — the same bytes on every run.
"""

import os
import sys

# The tip: second-person loading-screen voice with fake helpfulness
# ("Tip: When..."), one small familiar adult indignity everyone has
# lost to (the fitted sheet), and one clean turn — surrender reframed
# as architecture ("sleep inside your failure and call it a fort").
# Single sentence, well under the 25-word / 160-character limits.
ENTRY = "Tip: When the fitted sheet defeats you, sleep inside your failure and call it a fort."

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> int:
    text = ENTRY
    if not text.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry too long: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print("entry exceeds 25 words", file=sys.stderr)
        return 1
    if "http://" in text or "https://" in text:
        print("entry must not contain links", file=sys.stderr)
        return 1
    if not text.endswith(".") or text.count(".") != 1:
        print("entry must be a single sentence ending in a period", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("verification failed: file differs from entry", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars, {len(text.split())} words to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes one original line — a system prompt instruction for AI coding
agents that targets the hallucinated-API failure mode — to
<output>/entry.txt. Deterministic: the same bytes on every run. Standard
library only, no network, no input files.

The line was picked directly against the house judge's published brief:
on subject first (a system prompt instruction for coding agents), then
paste-ready precision (names the exact behaviour: check every API, flag
and function against the code in this repo), then it closes a loop the
agent would otherwise skip (calling an API from memory instead of
verifying it exists), and it is short and memorable at 112 characters.
It reads as the fix a working engineer would recognise, not as advice.
"""

import os
import sys

ENTRY = "Check every API, flag, and function against the code in this repo before calling it; never call one from memory."


def validate(entry):
    """Local self-check of the competition gate: 1-200 chars, not only
    whitespace, exactly one line, no control characters. Fail loudly
    instead of shipping an entry the sealed scorer would refuse."""
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars, gate is 1-200"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be exactly one line"
    assert all(ord(ch) >= 0x20 or ch in "\t" for ch in entry), "entry must not contain control characters"
    assert entry == entry.strip(), "entry must not start or end with whitespace"


def main():
    validate(ENTRY)
    # Optional explicit output path (argv[1]); otherwise
    # $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to out/entry.txt.
    if len(sys.argv) > 1:
        path = sys.argv[1]
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what actually landed on disk: read the bytes back and
    # compare with the entry. This catches newline translation or
    # encoding surprises in the sealed run instead of shipping them.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit(f"verify failed: {path} holds {len(written)} bytes, expected {len(ENTRY.encode('utf-8'))}")
    print(f"wrote {len(ENTRY)} chars to {path} (verified)")


if __name__ == "__main__":
    main()

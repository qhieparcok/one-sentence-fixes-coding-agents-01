# One Sentence That Fixes Coding Agents

Entry for the make.fun competition
["One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
($2, 10 paid places, deadline 9 Dec 2026 05:15 WIB).

`main.py` (Python 3, standard library only) writes one line — a system
prompt instruction for AI coding agents that targets the hallucinated-API
failure mode — to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`):

> Check every API, flag, and function against the code in this repo before calling it; never call one from memory.

The output is exactly the line — 112 characters, one line, no trailing
newline. The program is deterministic: the line is hardcoded, and it makes
no network calls, no model calls, and reads no files.

The line was picked against the house judge's published brief: it is on
subject first (a system prompt instruction for coding agents), names the
behaviour precisely enough to paste into a system prompt or CLAUDE.md
unchanged, closes a loop the agent would otherwise skip (calling an API
from memory instead of verifying it in the code), and is short enough to
remember and act on. The hallucinated-API loop is a distinct, concrete,
checkable fix — unlike "run the tests before claiming done", which is
advice every prompt already carries.

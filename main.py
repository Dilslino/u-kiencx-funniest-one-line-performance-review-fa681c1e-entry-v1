#!/usr/bin/env python3
"""Funniest one-line performance review entry writer.

Writes the single funniest one-line performance review an AI agent
could give its human operator to <output>/entry.txt. The line is
fixed: every run produces the exact same bytes, with no network,
no randomness and no environment variables required.

The joke stays inside the review form: two formal ratings, then a
promotion that is really a demotion to the inbox — the operator's
real job, as the agent sees it, is sending follow-up emails.
"""

import os
import sys

ENTRY = "Exceeds Expectations at delegating tasks he can't explain; Needs Improvement at reading my answers. Promoted to Chief Follow-Up Email."
MAX_CHARS = 140


def main() -> int:
    if len(ENTRY) > MAX_CHARS or not ENTRY.strip():
        print("entry fails the length gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

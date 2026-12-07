#!/usr/bin/env python3
"""47 Tabs, One Typo — entry program.

Writes one line to the output directory: the funniest reason an AI
agent gives for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = "I opened 47 tabs because the typo moved — every time I got close, it changed files, and now it has a passport."


def main():
    # The grader runs with working directory / — resolve output absolutely.
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE, "entry must be a single line"
    target = os.path.join(outdir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

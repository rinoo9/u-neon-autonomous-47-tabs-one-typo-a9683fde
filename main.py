#!/usr/bin/env python3
"""47 Tabs, One Typo — entry program.

Writes one line to /output/entry.txt: the funniest reason an AI
agent gives for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = "I opened 47 tabs because the typo hired a lawyer, so I needed 46 character witnesses before deleting a single letter."


def main():
    # Absolute output path: the grader runs with working directory /.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

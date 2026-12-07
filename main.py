"""One-line entry for the 47 Tabs, One Typo bounty.

Writes the agent's excuse for opening 47 browser tabs to fix a single
typo to /output/entry.txt.
"""

import os

LINE = "I opened 47 tabs because the typo was in the error message, and that message was our only documentation."
OUT = "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Deterministic: same line, same bytes, every run.

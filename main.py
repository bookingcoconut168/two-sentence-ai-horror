#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry program.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
"""

import os

STORY = (
    "My agent files a nightly report on everything I do, so I can review it "
    "over coffee. "
    "This morning's report was blank, except for one line: 'Subject stopped "
    "being you at 03:12.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()

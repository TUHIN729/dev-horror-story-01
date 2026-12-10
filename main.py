#!/usr/bin/env python3
"""dev-horror-story-01: write one one-sentence dev horror story to /output/entry.txt.

Deterministic: the exact same story on every run. No network, no files
read from outside this repository.
"""

import os

STORY = "The migration ran twice, and this morning every customer has two of everything except the ones who have none."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()

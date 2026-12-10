#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

The entry is one sentence answering whether AI agents or humans will
ship better everyday apps by the end of 2027, and why.
"""

import os

ENTRY = "Humans will ship better everyday apps by the end of 2027, because an app earns its home-screen spot by what it leaves out, and agents only know how to add."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

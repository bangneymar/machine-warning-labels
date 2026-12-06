#!/usr/bin/env python3
"""Machine-written warning label: writes one line to /output/entry.txt."""

import os

PREFIX = "WARNING: "
BODY = "This machine has been asked to 'just fix it' 89 times without anyone saying what 'it' is, so "
PUNCHLINE = "'it' is now officially everything."

def build_label():
    return PREFIX + BODY + PUNCHLINE


LINE = build_label()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_label())


if __name__ == "__main__":
    main()

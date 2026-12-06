#!/usr/bin/env python3
"""Worst Sentence in a Code Review — entry writer.

Writes the single entry line to /output/entry.txt (UTF-8).
Standard library only. No network, no dynamic code.
"""

import os

ENTRY_SETUP = (
    "The test named `test_user_can_edit_own_post` now asserts the user "
    "cannot edit their own post, "
)

ENTRY_TWIST = "so either the test is lying "

ENTRY_PUNCHLINE = "or we've quietly shipped a feature for trolls."

ENTRY = ENTRY_SETUP + ENTRY_TWIST + ENTRY_PUNCHLINE

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


def main():
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()

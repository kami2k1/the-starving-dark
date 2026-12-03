#!/usr/bin/env python3
"""Name the Final Boss — entry for make.fun bounty
u-shino-name-the-final-boss-bba81f6d.

The boss name is written to /output/entry.txt, exactly as the judge
reads it: one original name, three words, nothing else.
"""
import os

NAME = "The Unmaking King"
# Why this name: "Unmaking" gives the menace (a king who unmakes the
# world itself, not just a place or a creature), "King" gives the scale
# and the title spoken before the last fight. Three plain words, easy to
# remember days later, no familiar fantasy parts blended together — it
# is an ending, not a hunger, a lord or a god.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)
    print(NAME)


if __name__ == "__main__":
    main()

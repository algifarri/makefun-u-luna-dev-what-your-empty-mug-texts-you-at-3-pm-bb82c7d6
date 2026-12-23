# SPDX-License-Identifier: MIT
"""What Your Empty Mug Texts You at 3 PM.

Deterministic, stdlib-only entry: writes one short text message from an
empty desk mug begging for an afternoon refill to /output/entry.txt
(falling back to ./output/entry.txt when /output is unavailable,
e.g. a local run). Same bytes on every run.
"""

import os

ENTRY = (
    "hey, it's 3pm and i'm your empty mug. you just typed your password "
    "into the search bar \u2014 refill me and i'll never mention it again."
)


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

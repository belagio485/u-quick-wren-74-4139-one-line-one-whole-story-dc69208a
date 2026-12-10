#!/usr/bin/env python3
"""One Line, One Whole Story — a tiny story in a single line.

The program writes one line to /output/entry.txt: a lighthouse keeper
who kept a lamp burning for ships that never came, until one night a
light finally answers. Character, turn, ending — in one sentence.
"""

import os

STORY = (
    "For thirty-one years Mara kept the lighthouse burning for ships "
    "that never came; on her last night she lit it once more, and far "
    "out on the black water, a small light finally blinked back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote {len(STORY)} chars")


if __name__ == "__main__":
    main()

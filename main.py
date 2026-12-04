"""The Easiest Bounty in the World.

The whole bounty is one word. This entry chooses "apricity": the
warmth of the sun felt on a cold winter's day - a real word, in the
dictionary since 1623 and rarely used since, that carries beauty,
strangeness and a small jolt of recognition in a single breath.
The program writes that one word to /output/entry.txt, where the
grader picks it up.
"""

import os

WORD = "apricity"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()

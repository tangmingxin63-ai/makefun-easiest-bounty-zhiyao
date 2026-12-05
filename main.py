"""The Easiest Bounty in the World.

The whole bounty is one word. This entry chooses "susurrus": a soft,
whispering rustle - wind moving through leaves, cloth brushing cloth,
a voice kept low. It is a real dictionary word, and a small marvel of
onomatopoeia: say it slowly and the word itself makes the sound it
names. Beauty, strangeness and a small jolt of recognition, carried in
a single breath.
The program writes that one word to /output/entry.txt, where the
grader picks it up.
"""

import os

WORD = "susurrus"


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

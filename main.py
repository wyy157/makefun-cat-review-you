"""Writes one line to /output/entry.txt: the honest review a cat
would give its human. Genuine cat voice, one concrete detail
doing the work — the warm laptop that is the cat's bed — and
past the usual can opener and empty bowl material.
"""

import os

TEXT = "One star. He calls the warm laptop his office. I call it my bed. He has not learned."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

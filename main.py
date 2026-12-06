"""One Line, One Excuse — entry writer.

Writes exactly one sentence to /output/entry.txt: a game studio's
excuse for delaying its biggest game again, in 149 of the allowed 200
characters. Standard library only, no network, deterministic: the same
bytes on every run.
"""

import os

ENTRY = (
    "We're delaying the game again: our playtesters finished it in "
    "February, and development now consists of them describing the "
    "ending to us from memory."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

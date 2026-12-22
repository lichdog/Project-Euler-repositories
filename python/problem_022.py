"""Score the given list of names by alphabetical position times letter values, and total the scores.

Approach: Read data/0022_names.txt, sort the names, and weight each letter sum by its rank.
Answer: 871198282
"""
from pathlib import Path

def data_path(name):
    here = Path(__file__).resolve().parent
    for cand in (here / "data" / name, Path.cwd() / "data" / name, here.parent / "data" / name):
        if cand.exists():
            return cand
    return here / "data" / name

import re

def solve():
    names = sorted(re.findall(r"[A-Z]+", data_path("0022_names.txt").read_text()))
    return sum(rank * sum(ord(ch) - 64 for ch in name)
               for rank, name in enumerate(names, start=1))


if __name__ == "__main__":
    print(solve())

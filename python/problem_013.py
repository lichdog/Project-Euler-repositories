"""Find the first ten digits of the total of the given hundred 50-digit numbers.

Approach: Read the numbers from data/ and add them with Python's arbitrary-precision integers.
Answer: 5537376230
"""
from pathlib import Path

def data_path(name):
    here = Path(__file__).resolve().parent
    for cand in (here / "data" / name, Path.cwd() / "data" / name, here.parent / "data" / name):
        if cand.exists():
            return cand
    return here / "data" / name

def solve():
    numbers = data_path("0013_numbers.txt").read_text().split()
    return int(str(sum(int(x) for x in numbers))[:10])


if __name__ == "__main__":
    print(solve())

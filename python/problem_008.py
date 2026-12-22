"""Find the greatest product of thirteen neighbouring digits in the given 1000-digit number.

Approach: Read the digit string from data/ and multiply every length-13 window.
Answer: 23514624000
"""
from pathlib import Path

def data_path(name):
    here = Path(__file__).resolve().parent
    for cand in (here / "data" / name, Path.cwd() / "data" / name, here.parent / "data" / name):
        if cand.exists():
            return cand
    return here / "data" / name

from math import prod

def solve():
    digits = [int(ch) for ch in data_path("0008_series.txt").read_text() if ch.isdigit()]
    return max(prod(digits[i:i + 13]) for i in range(len(digits) - 12))


if __name__ == "__main__":
    print(solve())

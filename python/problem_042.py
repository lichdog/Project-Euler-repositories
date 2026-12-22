"""Problem 42: Count words in the supplied list whose letter-value sum is a triangle number.
Approach: Read the data file beside this script, score each word, and test membership in a triangle-number set.
Answer: 162
"""
import re
from pathlib import Path

def solve():
    path = Path(__file__).resolve().parent / "data" / "0042_words.txt"
    words = re.findall(r"[A-Z]+", path.read_text(encoding="utf-8"))
    triangles = {n * (n + 1) // 2 for n in range(1, 100)}
    return sum(
        sum(ord(ch) - 64 for ch in word) in triangles
        for word in words
    )

if __name__ == "__main__":
    print(solve())

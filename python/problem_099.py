"""Problem 99: Find the line with the greatest base-exponent value in the data file.
Approach: Compare exponent times log(base) instead of computing the huge powers.
Answer: 709
"""
from math import log
from pathlib import Path
def solve():
    path = Path(__file__).resolve().parent / "data" / "0099_base_exp.txt"
    best_line, best_value = None, -1.0
    for number, line in enumerate(path.read_text().splitlines(), start=1):
        if not line.strip():
            continue
        base, exponent = map(int, line.split(","))
        value = exponent * log(base)
        if value > best_value:
            best_value, best_line = value, number
    return best_line
if __name__ == "__main__":
    print(solve())

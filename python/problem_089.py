"""Problem 89: Count characters saved by writing given Roman numerals in minimal form.
Approach: Parse each numeral to its value, regenerate the canonical minimal form, compare lengths.
Answer: 743
"""
from pathlib import Path
VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
TABLE = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
         (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
def parse(text):
    total = 0
    for i, ch in enumerate(text):
        value = VALUES[ch]
        total += -value if i + 1 < len(text) and VALUES[text[i + 1]] > value else value
    return total
def minimal(number):
    out = []
    for value, symbol in TABLE:
        while number >= value:
            out.append(symbol)
            number -= value
    return "".join(out)
def solve():
    path = Path(__file__).resolve().parent / "data" / "0089_roman.txt"
    lines = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    return sum(len(line) - len(minimal(parse(line))) for line in lines)
if __name__ == "__main__":
    print(solve())

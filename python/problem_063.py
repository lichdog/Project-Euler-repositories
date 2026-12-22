"""Count positive integers that are an nth power with exactly n digits.

Approach: for each exponent, test bases 1..9 (base 10 already has too many
digits) and count powers whose digit count equals the exponent.
Answer: 49
"""


def solve():
    count = 0
    for exponent in range(1, 100):
        for base in range(1, 10):
            if len(str(base ** exponent)) == exponent:
                count += 1
    return count


if __name__ == "__main__":
    print(solve())

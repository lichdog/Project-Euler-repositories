"""Problem 124: Find the ten-thousandth number up to one hundred thousand when ordered by radical, then by value.
Approach: Sieve the radicals by multiplying each prime into its multiples, then sort.
Answer: 21417
"""


def solve():
    limit = 100000
    radical = [1] * (limit + 1)
    for p in range(2, limit + 1):
        if radical[p] == 1:
            for multiple in range(p, limit + 1, p):
                radical[multiple] *= p
    ordered = sorted(range(1, limit + 1), key=lambda n: (radical[n], n))
    return ordered[9999]


if __name__ == "__main__":
    print(solve())

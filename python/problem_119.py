"""Problem 119: Find the thirtieth number that equals a power of its own digit sum.
Approach: Generate powers a^n below 10^18 for every possible digit sum a and keep those whose digit sum is exactly a.
Answer: 248155780267521
"""


def solve():
    limit = 10 ** 18
    values = set()
    for a in range(2, 9 * 18 + 1):
        value = a * a
        while value < limit:
            if sum(map(int, str(value))) == a:
                values.add(value)
            if value > limit // a:
                break
            value *= a
    return sorted(values)[29]


if __name__ == "__main__":
    print(solve())

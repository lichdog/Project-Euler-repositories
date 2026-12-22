"""Problem 359: Sum of Hilbert-hotel occupants over factor pairs of a large number.
https://projecteuler.net/problem=359
Approach: Each floor's occupants have consecutive sums that are consecutive
squares, starting from a square determined by the floor number; summing the
resulting alternating square series gives a quadratic formula per parity.
"""


def person(f, r):
    if f == 1:
        a1, s0 = 1, 2
    else:
        a1 = f * f // 2
        s0 = 2 * (f // 2) + 1
    if r % 2 == 1:
        k = (r - 1) // 2
        return a1 + 2 * k * k + (2 * s0 - 1) * k
    k = r // 2
    return (s0 + 2 * k - 2) ** 2 - a1 - 2 * (k - 1) ** 2 - (2 * s0 - 1) * (k - 1)


def solve():
    target = 71328803586048
    total = 0
    d = 1
    while d * d <= target:
        if target % d == 0:
            total += person(d, target // d)
            if d * d != target:
                total += person(target // d, d)
        d += 1
    return f"{total % 10 ** 8:08d}"


if __name__ == "__main__":
    print(solve())

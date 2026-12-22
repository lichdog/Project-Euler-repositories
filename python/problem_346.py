"""Problem 346: Sum of strong repunits below 10^12.
https://projecteuler.net/problem=346
Approach: Every integer above 1 is a two-digit repunit in base n-1, so generate all repunits of length at least three in every base and deduplicate, plus 1.
"""


def strong_repunits(limit):
    values = {1}
    length = 3
    while (1 << length) - 1 < limit:
        base = 2
        while True:
            value = (base**length - 1) // (base - 1)
            if value >= limit:
                break
            values.add(value)
            base += 1
        length += 1
    return values


def solve():
    return sum(strong_repunits(10**12))


if __name__ == "__main__":
    print(solve())

"""Problem 676: Matching Digits.
https://projecteuler.net/problem=676
Approach: A set bit at position p contributes 2^(p mod l) to the digit
sum in base 2^l and 2^(p mod k) to the digit sum in base 2^k.  (When l
does not divide k these contributions can cancel across positions, so
the matching numbers are not simply those with restricted bit
positions.)  A tight binary DP over the difference of the two digit
sums therefore tracks, for each difference, the count of prefixes and
the sum of their values; the answer sums the required (k, l) pairs
modulo 10^16.
"""


def matching_sum(n, k, l):
    """Sum of i <= n whose digit sums in bases 2^k and 2^l agree."""
    # dp[(tight, diff)] = (count, total); diff = d(i, 2^l) - d(i, 2^k)
    # accumulated over the bits processed so far.
    dp = {(1, 0): (1, 0)}
    for pos in range(n.bit_length() - 1, -1, -1):
        bound_bit = (n >> pos) & 1
        contrib = (1 << (pos % l)) - (1 << (pos % k))
        ndp = {}
        for (tight, diff), (count, total) in dp.items():
            for bit in (0, 1):
                if tight and bit > bound_bit:
                    continue
                key = (tight and bit == bound_bit, diff + (contrib if bit else 0))
                c2, s2 = ndp.get(key, (0, 0))
                ndp[key] = (c2 + count, s2 + total + count * (bit << pos))
        dp = ndp
    return sum(total for (_, diff), (_, total) in dp.items() if diff == 0)


def solve():
    total = sum(
        matching_sum(10**16, k, l)
        for k in range(3, 7)
        for l in range(1, k - 1)
    )
    return f"{total % 10**16:016d}"


if __name__ == "__main__":
    print(solve())

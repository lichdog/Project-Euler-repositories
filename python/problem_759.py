"""
Project Euler 759: A Squared Recurrence
https://projecteuler.net/problem=759

Sum of squares of a recursively defined function up to 10^16,
modulo 1,000,000,007.

Approach: induction on the recurrence shows f(n) = n * s_2(n), where
s_2(n) is the binary digit sum (popcount) of n.  Indeed both sides
double when n is doubled, and for odd arguments the given recurrence
is exactly (2n+1)(s_2(n)+1).  So we need
sum_{i<=N} i^2 * popcount(i)^2.  This is evaluated by splitting
[0, N] into dyadic blocks [0, 2^k) shifted by a prefix; for a block
we maintain the nine aggregates sum of x^a * popcount(x)^b for
a, b in {0, 1, 2}, which are closed under the block-doubling
recurrence and under shifting by a prefix value and popcount.
All arithmetic is modulo MOD.  This gives S(10) = 1530 and
S(100) = 4798445.

Answer: 282771304
"""

MOD = 1_000_000_007


def block_aggregates(k: int):
    """Aggregates over x in [0, 2^k): agg[a][b] = sum x^a popcount(x)^b."""
    # k = 0: only x = 0.
    agg = [[0] * 3 for _ in range(3)]
    agg[0][0] = 1
    for bit in range(k):
        h = 1 << bit  # the new highest bit value
        new = [[0] * 3 for _ in range(3)]
        for a in range(3):
            for b in range(3):
                # Half with the new bit 0: unchanged.
                total = agg[a][b]
                # Half with the new bit 1: x -> x + h, popcount -> popcount + 1.
                # Expand (x+h)^a (p+1)^b.
                for i in range(a + 1):
                    # coefficient of x^i h^(a-i)
                    from math import comb

                    ca = comb(a, i) * pow(h, a - i, MOD)
                    for j in range(b + 1):
                        cb = comb(b, j)
                        total += ca * cb * agg[i][j]
                new[a][b] = total % MOD
        agg = new
    return agg


def shifted_block_sum(agg, prefix_value: int, prefix_pop: int) -> int:
    """Sum of (prefix+x)^2 (prefix_pop+popcount(x))^2 over a block."""
    from math import comb

    total = 0
    for i in range(3):
        ca = comb(2, i) * pow(prefix_value, 2 - i, MOD)
        for j in range(3):
            cb = comb(2, j) * pow(prefix_pop, 2 - j, MOD)
            total += ca * cb * agg[i][j]
    return total % MOD


def solve() -> int:
    n = 10**16
    total = 0
    prefix_value = 0
    prefix_pop = 0
    # Walk bits from high to low; when a bit is set, the block of
    # numbers with this bit 0 (and the same higher prefix) is included.
    for bit in range(n.bit_length() - 1, -1, -1):
        if (n >> bit) & 1:
            agg = block_aggregates(bit)
            total = (total + shifted_block_sum(agg, prefix_value, prefix_pop)) % MOD
            prefix_value += 1 << bit
            prefix_pop += 1
    # Include n itself.
    total = (total + pow(n, 2, MOD) * prefix_pop * prefix_pop) % MOD
    print(total)
    return total


if __name__ == "__main__":
    solve()

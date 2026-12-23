"""Problem 561: Sum of 2-adic valuations of divisor-pair counts for primorial powers.
https://projecteuler.net/problem=561
Approach: The pair count factorises in terms of t = exponent+1; LTE gives its 2-adic valuation in each residue class of t, and the remaining sums are elementary counts of factors of two.
"""


def sum_v2(n):
    """Sum of v2(i) for 1 <= i <= n."""
    total = 0
    power = 2
    while power <= n:
        total += n // power
        power *= 2
    return total


def solve():
    m = 904961  # odd, which is what the LTE step uses
    n = 10**12
    # t = i+1 runs from 2 to n+1.
    # Even t = 2s contributes m*v2(s), for s <= n/2.
    total = m * sum_v2(n // 2)
    # t = 1 mod 4, t = 4k+1 with 1 <= k <= n/4, contributes
    # v2((t-1)/2) = 1 + v2(k).  t = 3 mod 4 contributes nothing.
    k_max = n // 4
    total += k_max + sum_v2(k_max)
    return total


if __name__ == "__main__":
    print(solve())

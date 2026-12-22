"""Count reduced fractions between 1/3 and 1/2 with denominator at most
12000.

Approach: count all (not necessarily reduced) numerator/denominator pairs in
the range with a closed-form floor sum, then extract the reduced count by
Mobius inversion over the common divisor.
Answer: 7295372
"""


def pair_count(m):
    """Pairs (n, d), 1 <= d <= m, with d/3 < n < d/2."""
    # Per d the count is floor((d-1)/2) - floor(d/3); sum both in O(1).
    half = (m - 1) ** 2 // 4 if m >= 1 else 0
    q, r = divmod(m, 3)
    third = 3 * q * (q - 1) // 2 + (r + 1) * q
    return half - third


def mobius_upto(limit):
    mu = [0] * (limit + 1)
    mu[1] = 1
    primes = []
    composite = bytearray(limit + 1)
    for i in range(2, limit + 1):
        if not composite[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > limit:
                break
            composite[i * p] = 1
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def solve():
    limit = 12_000
    mu = mobius_upto(limit)
    return sum(mu[k] * pair_count(limit // k) for k in range(1, limit + 1))


if __name__ == "__main__":
    print(solve())

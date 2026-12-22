"""Count reduced proper fractions with denominator at most 1,000,000.

Approach: the count is the summatory totient sum_{d=2}^{10^6} phi(d),
computed with a linear sieve.
Answer: 303963552391
"""


def solve():
    limit = 1_000_000
    phi = [0] * (limit + 1)
    phi[1] = 1
    primes = []
    composite = bytearray(limit + 1)
    for i in range(2, limit + 1):
        if not composite[i]:
            primes.append(i)
            phi[i] = i - 1
        for p in primes:
            if i * p > limit:
                break
            composite[i * p] = 1
            if i % p == 0:
                phi[i * p] = phi[i] * p
                break
            phi[i * p] = phi[i] * (p - 1)
    return sum(phi[2:])


if __name__ == "__main__":
    print(solve())

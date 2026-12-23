"""
Project Euler 773: Roulette
https://projecteuler.net/problem=773

Sum of the 97-Ruff numbers below the product of the defining primes
that end in the digit 7, modulo 1,000,000,007.

Approach: write P for the product of the first k primes ending in 7.
Inclusion-exclusion over the primes 2, 5 and those k primes, applied
to the arithmetic progression of numbers below 10P ending in 7,
collapses: the terms involving the factor 5 contribute
5P * prod(p_i - 1), and the remaining alternating sum over subsets
of the k primes depends only on the subset size modulo 4 (through
the inverse of the subset product modulo 10), giving
S = sum_s (-1)^s C(k, s) r_s with (r_0, r_1, r_2, r_3) = (7, 1, 3, 9).
Hence F(k) = P * (5 * prod(p_i - 1) + S), which gives
F(3) = 76101452 as in the statement.

Answer: 556206950
"""

from math import comb, prod

MOD = 1_000_000_007


def primes_ending_in_7(k: int):
    result = []
    candidate = 7
    while len(result) < k:
        if all(candidate % d for d in range(3, int(candidate**0.5) + 1, 2)):
            result.append(candidate)
        candidate += 10
    return result


def solve() -> int:
    k = 97
    primes = primes_ending_in_7(k)
    residues = (7, 1, 3, 9)
    alternating = sum(
        (-1) ** s * comb(k, s) * residues[s % 4] for s in range(k + 1)
    )
    value = prod(primes) * (5 * prod(p - 1 for p in primes) + alternating)
    answer = value % MOD
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

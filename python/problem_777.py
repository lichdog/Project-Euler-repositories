"""Sum over Lissajous curve self-crossings.

https://projecteuler.net/problem=777

Approach: for coprime a, b the crossing sum is
    d(a, b) = 2ab - 3(a+b)/2            if 10 does not divide ab,
    d(a, b) = (2ab - 3a - 3b + 4)/4     if 10 divides ab
(the second case is where crossings coincide because of the pi/10 phase).
The first formula is summed over coprime pairs by Möbius inversion; the
exceptional pairs, where (gcd(a,10), gcd(b,10)) is (1,10), (10,1), (2,5)
or (5,2), get the correction 1 + 3(a+b)/4 - 3ab/2, also summed by Möbius inversion
with residue classes modulo 10.

Answer: 2.533018434e23
"""

from math import gcd


def mobius_upto(n: int) -> list[int]:
    mu = [1] * (n + 1)
    primes = []
    is_comp = [False] * (n + 1)
    mu[0] = 0
    for i in range(2, n + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            is_comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def count_sum_residues(M: int, L: int, residues) -> tuple[int, int]:
    """Count and sum of x in [L, M] with x % 10 in residues."""
    cnt = 0
    total = 0
    for r in residues:
        # smallest x >= L with x % 10 == r
        first = L + ((r - L) % 10)
        if first > M:
            continue
        k = (M - first) // 10 + 1
        cnt += k
        total += k * first + 10 * k * (k - 1) // 2
    return cnt, total


def s(n: int) -> float:
    mu = mobius_upto(n)
    # four times the sum of the generic formula over coprime 2<=a,b<=n
    four = 0
    for d in range(1, n + 1):
        if mu[d] == 0:
            continue
        M = n // d
        L = 2 if d == 1 else 1
        if M < L:
            continue
        cnt = M - L + 1
        sx = (L + M) * cnt // 2
        four += mu[d] * (8 * d * d * sx * sx - 12 * d * sx * cnt)
    # exceptional correction: sum of 1 + 3(a+b)/4 - 3ab/2; times four
    residue_sets = {
        1: (1, 3, 7, 9),
        2: (2, 4, 6, 8),
        5: (5,),
        10: (0,),
    }
    # For each d coprime to 10 and each type, x-residue sets are
    # d^{-1} * R (mod 10).  Precompute by d % 10.
    inv_mod10 = {1: 1, 3: 7, 7: 3, 9: 9}
    types = [(1, 10), (2, 5)]  # doubled by symmetry
    precomp = {}
    for dmod, inv in inv_mod10.items():
        for ga, gb in types:
            ra = tuple(sorted((inv * r) % 10 for r in residue_sets[ga]))
            rb = tuple(sorted((inv * r) % 10 for r in residue_sets[gb]))
            precomp[(dmod, ga, gb)] = (ra, rb)
    four_corr = 0
    for d in range(1, n + 1):
        if mu[d] == 0 or gcd(d, 10) != 1:
            continue
        M = n // d
        L = 2 if d == 1 else 1
        if M < L:
            continue
        for ga, gb in types:
            ra, rb = precomp[(d % 10, ga, gb)]
            ca, sxa = count_sum_residues(M, L, ra)
            cb, sxb = count_sum_residues(M, L, rb)
            if ca and cb:
                # pairs (a,b) and swapped (b,a): factor 2 outside;
                # four times correction per pair = 4 + 3(a+b) - 6ab
                sum_a = d * sxa
                sum_b = d * sxb
                four_corr += 2 * mu[d] * (
                    4 * ca * cb + 3 * (cb * sum_a + ca * sum_b)
                    - 6 * sum_a * sum_b
                )
    return (four + four_corr) / 4


def solve() -> str:
    value = s(10**6)
    mantissa, exponent = f"{value:.9e}".split("e")
    text = f"{mantissa}e{int(exponent)}"
    # 10 significant digits: mantissa with 9 digits after the point
    print(text)
    return text


if __name__ == "__main__":
    solve()

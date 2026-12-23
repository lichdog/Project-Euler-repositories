"""Problem 651: Patterned cylinders with exactly m colours, summed over Fibonacci sizes.
https://projecteuler.net/problem=651
Approach: Burnside's lemma for the cylinder symmetry group: translations in
both directions and independent reversals of the axial and circumferential
coordinates.  Cycle counts for the four sign combinations are grouped by
divisors (for translations) and fixed-point counts (for reversals), giving
the number of colourings from a palette of each size; binomial inversion
then extracts those using exactly m colours.  All arithmetic is modulo
1,000,000,007, which does not divide the group order here.
"""
import math

MOD = 1_000_000_007


def divisors(n):
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
        i += 1
    return small + large[::-1]


def phi(n):
    result, x, p = n, n, 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            result -= result // p
        p += 1 if p == 2 else 2
    if x > 1:
        result -= result // x
    return result


def _fixed_dist(n):
    """(fixed points, number of reversals) pairs for x -> -x + s on Z_n."""
    if n % 2:
        return [(1, n)]
    return [(2, n // 2), (0, n // 2)]


def palette_count(m, a, b):
    """Orbits of colourings of an a-by-b cylinder using colours from m."""
    total = 0
    # Translation / translation: cycle lengths a/u and b/v.
    for u in divisors(a):
        for v in divisors(b):
            coeff = phi(a // u) * phi(b // v)
            cycles = u * v * math.gcd(a // u, b // v)
            total += coeff * pow(m, cycles, MOD)
    # Translation in one direction, reversal in the other.
    for u in divisors(a):
        length = a // u
        for fixed, count in _fixed_dist(b):
            cycles = u * (fixed + ((b - fixed) // 2) * math.gcd(length, 2))
            total += phi(length) * count * pow(m, cycles, MOD)
    for v in divisors(b):
        length = b // v
        for fixed, count in _fixed_dist(a):
            cycles = v * (fixed + ((a - fixed) // 2) * math.gcd(length, 2))
            total += phi(length) * count * pow(m, cycles, MOD)
    # Reversal / reversal.
    for fa, ca in _fixed_dist(a):
        for fb, cb in _fixed_dist(b):
            cycles = (
                fa * fb
                + fa * ((b - fb) // 2)
                + ((a - fa) // 2) * fb
                + 2 * ((a - fa) // 2) * ((b - fb) // 2)
            )
            total += ca * cb * pow(m, cycles, MOD)
    return total % MOD * pow(4 * a * b, -1, MOD) % MOD


def exactly(m, a, b):
    """f(m, a, b) modulo MOD, by binomial inversion over palette size."""
    exact = []
    for k in range(m + 1):
        value = palette_count(k, a, b)
        value -= sum(math.comb(k, j) * exact[j] for j in range(k))
        exact.append(value % MOD)
    return exact[m]


def solve():
    fib = [0, 1]
    for _ in range(2, 41):
        fib.append(fib[-1] + fib[-2])
    return sum(exactly(i, fib[i - 1], fib[i]) for i in range(4, 41)) % MOD


if __name__ == "__main__":
    print(solve())

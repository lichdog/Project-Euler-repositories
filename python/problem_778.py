"""Freshman's product sum over digitwise products.

https://projecteuler.net/problem=778

Approach: decimal positions are independent.  For one position, let c_d be
the count of integers in [0, M] whose digit there is d.  The generating
polynomial P(z) = sum_d c_d z^d, with exponents multiplied modulo 10,
raised to the R-th power gives, for each digit t, the number of R-tuples
whose digitwise product at this position is t.  Binary exponentiation with
multiplicative convolution modulo 10 (all counts modulo 1,000,000,009)
gives each position's contribution 10^i * sum_t t * coeff_t.

Answer: 146133880
"""

MOD = 1_000_000_009


def digit_counts(M: int, pos: int) -> list[int]:
    """Counts of digits at decimal position pos among 0..M."""
    factor = 10**pos
    higher = M // (factor * 10)
    current = (M // factor) % 10
    lower = M % factor
    counts = [higher * factor] * 10
    for d in range(current):
        counts[d] += factor
    counts[current] += lower + 1
    return [c % MOD for c in counts]


def multiply(p: list[int], q: list[int]) -> list[int]:
    """Multiplicative convolution: exponents multiply modulo 10."""
    r = [0] * 10
    for i, pi in enumerate(p):
        if pi:
            for j, qj in enumerate(q):
                if qj:
                    r[(i * j) % 10] = (r[(i * j) % 10] + pi * qj) % MOD
    return r


def poly_power(p: list[int], e: int) -> list[int]:
    # identity for multiplicative convolution is z^1
    result = [0, 1] + [0] * 8
    base = p[:]
    while e:
        if e & 1:
            result = multiply(result, base)
        base = multiply(base, base)
        e >>= 1
    return result


def F(R: int, M: int) -> int:
    total = 0
    place = 1
    pos = 0
    while place <= M or pos == 0:
        counts = digit_counts(M, pos)
        coeffs = poly_power(counts, R)
        digit_sum = sum(t * coeffs[t] for t in range(10)) % MOD
        total = (total + place * digit_sum) % MOD
        place *= 10
        pos += 1
        if place > M and pos > 0:
            # higher positions are all zero digit; product digit is 0
            break
    return total


def solve() -> int:
    ans = F(234567, 765432)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

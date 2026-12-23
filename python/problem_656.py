"""Problem 656: Palindromic prefixes of Beatty sequences for sqrt(beta), beta <= 1000.
https://projecteuler.net/problem=656
Approach: Only the fractional part theta of sqrt(beta) matters.  For the
characteristic Sturmian word of slope theta, with continued-fraction
partial quotients d_i and convergent denominators q_i, the palindromic
prefix lengths are 1..d_1 followed by blocks stepping from q_{2m+1} to
q_{2m+3} in steps of q_{2m+2}, repeated d_{2m+3} times.  The quotients are
generated exactly from the quadratic irrational, block sums are arithmetic
series, and everything is accumulated modulo 10^15.
"""
import math

MOD = 10**15


def partial_quotients(beta, count):
    """First `count` partial quotients of frac(sqrt(beta)) after the 0."""
    a0 = math.isqrt(beta)
    # Reciprocal of theta is (sqrt(beta) + a0) / (beta - a0^2); iterate
    # values (sqrt(beta) + m) / d exactly.
    m, d = a0, beta - a0 * a0
    result = []
    root = math.sqrt(beta)
    for _ in range(count):
        a = (a0 + m) // d
        while (a + 1) * d - m <= root:
            a += 1
        while a * d - m > root:
            a -= 1
        result.append(a)
        m = -(m - a * d)
        d = (beta - m * m) // d
    return result


def palindromic_sum(beta, wanted=100):
    """Sum of the first `wanted` palindromic prefix lengths, modulo 10^15."""
    # Enough quotients: each block contributes at least one length.
    quotients = partial_quotients(beta, 2 * wanted + 10)
    # q[0] = 1, q[1] = d_1, q[i] = d_i q[i-1] + q[i-2] (mod MOD).
    q = [1, quotients[0] % MOD]
    for d in quotients[1:]:
        q.append((d * q[-1] + q[-2]) % MOD)
    total = 0
    remaining = wanted
    first = min(quotients[0], remaining)
    total += first * (first + 1) // 2
    remaining -= first
    n = 1  # block from q[n] to q[n+2], step q[n+1], repeated d_{n+2}
    while remaining > 0:
        repeat = quotients[n + 1]
        take = min(repeat, remaining)
        # Sum_{s=1}^{take} (q[n] + s q[n+1]).
        total += take * q[n] + q[n + 1] * take * (take + 1) // 2
        total %= MOD
        remaining -= take
        n += 2
    return total % MOD


def solve():
    return sum(
        palindromic_sum(beta)
        for beta in range(2, 1001)
        if math.isqrt(beta) ** 2 != beta
    ) % MOD


if __name__ == "__main__":
    print(solve())

"""Problem 553: Number of families of subsets with ten intersection-graph components.
https://projecteuler.net/problem=553
Approach: Exponential generating functions give the component series as log(sum 2^(2^n-1) x^n/n!) - x; the required coefficient comes from its tenth power times e^x, with series operations done by split dot products modulo 1,000,000,007.
"""
import numpy as np

MOD = 1_000_000_007
SPLIT = 1 << 15


def split_dot(a_low, a_high, b_low, b_high):
    """Dot product modulo MOD of two vectors given in 15-bit halves."""
    return (
        int(np.dot(a_low, b_low))
        + SPLIT * (int(np.dot(a_low, b_high)) + int(np.dot(a_high, b_low)))
        + SPLIT * SPLIT * int(np.dot(a_high, b_high))
    ) % MOD


def convolution(a, b, n):
    """First n+1 coefficients of a*b modulo MOD."""
    a_low = (a & (SPLIT - 1)).astype(np.int64)
    a_high = (a >> 15).astype(np.int64)
    b_low = (b & (SPLIT - 1)).astype(np.int64)
    b_high = (b >> 15).astype(np.int64)
    c = np.zeros(n + 1, dtype=np.int64)
    for t in range(n + 1):
        # sum_{i=0..t} a[i] * b[t-i]
        c[t] = split_dot(
            a_low[: t + 1],
            a_high[: t + 1],
            b_low[t::-1],
            b_high[t::-1],
        )
    return c


def component_series(n, inv_fact):
    """Coefficients a[0..n] of log(T(x)) - x, where T is as above."""
    t = np.zeros(n + 1, dtype=np.int64)
    value = 1  # 2^(2^0 - 1)
    for i in range(n + 1):
        t[i] = value * int(inv_fact[i]) % MOD
        value = 2 * value * value % MOD
    t_low = (t & (SPLIT - 1)).astype(np.int64)
    t_high = (t >> 15).astype(np.int64)
    # d = T'/T, from (i+1) t[i+1] = sum_{j=0..i} d[j] t[i-j].
    d = np.zeros(n, dtype=np.int64)
    d_low = np.zeros(n, dtype=np.int64)
    d_high = np.zeros(n, dtype=np.int64)
    for i in range(n):
        convolution_sum = split_dot(
            d_low[:i], d_high[:i], t_low[i:0:-1], t_high[i:0:-1]
        )
        d[i] = ((i + 1) * int(t[i + 1]) - convolution_sum) % MOD
        d_low[i] = d[i] & (SPLIT - 1)
        d_high[i] = d[i] >> 15
    a = np.zeros(n + 1, dtype=np.int64)
    for i in range(n):
        a[i + 1] = d[i] * pow(i + 1, MOD - 2, MOD) % MOD
    if n >= 1:
        a[1] = (a[1] - 1) % MOD
    return a


def count_components(n, k):
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    a = component_series(n, inv_fact)
    power = np.zeros(n + 1, dtype=np.int64)
    power[0] = 1
    for _ in range(k):
        power = convolution(power, a, n)
    coeff = sum(
        int(power[i]) * inv_fact[n - i] for i in range(n + 1)
    ) % MOD
    return coeff * fact[n] % MOD * pow(fact[k], MOD - 2, MOD) % MOD


def solve():
    return count_components(10_000, 10)


if __name__ == "__main__":
    print(solve())

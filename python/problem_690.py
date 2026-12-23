"""Problem 690: Number of Tom graphs on 2019 vertices, modulo 1e9+7.
https://projecteuler.net/problem=690
Approach: Tom's checks form a predetermined sequence (he learns nothing until he catches Jerry). A cycle lets Jerry evade forever (choose an avoiding walk backwards along the cycle), and a vertex with three branches of height at least 3 also lets him evade; conversely a forest with no such vertex -- a forest of lobsters, i.e. trees whose leaf-stripping twice leaves a path -- can be searched. Lobsters are counted by their core path: attachments at a core vertex are partitions (part 1 = direct leaf, part m >= 2 = a broom of m vertices), endpoints need a broom, and sequences are taken up to reversal; the cases of core a single vertex or empty are counted separately. The forest transform prod (1-x^n)^(-l_n) then gives T(2019). Series arithmetic is modulo 1e9+7 with numpy convolutions.
"""
import numpy as np

MOD = 1_000_000_007
N = 2019


def conv(a, b, n=N):
    a = np.asarray(a, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    c = np.zeros(n + 1, dtype=np.int64)
    for i in range(n + 1):
        if a[i]:
            c[i:] = (c[i:] + a[i] * b[:n + 1 - i]) % MOD
    return c


def series_inv(d, n=N):
    """Inverse of a series with d[0] = 1, by Newton iteration."""
    inv = np.zeros(n + 1, dtype=np.int64)
    inv[0] = 1
    size = 1
    while size <= n:
        new_size = min(size * 2, n + 1)
        di = conv(d[:new_size], inv[:new_size], new_size - 1)
        two_minus = (-di) % MOD
        two_minus[0] = (2 - di[0]) % MOD
        inv[:new_size] = conv(inv[:new_size], two_minus, new_size - 1)
        size = new_size
    return inv


def partition_series(n=N):
    """p[0..n] modulo MOD, by Euler's pentagonal recurrence."""
    p = [0] * (n + 1)
    p[0] = 1
    for m in range(1, n + 1):
        total = 0
        k = 1
        while True:
            g1 = k * (3 * k - 1) // 2
            g2 = k * (3 * k + 1) // 2
            if g1 > m and g2 > m:
                break
            sign = 1 if k % 2 else -1
            if g1 <= m:
                total += sign * p[m - g1]
            if g2 <= m:
                total += sign * p[m - g2]
            k += 1
        p[m] = total % MOD
    return np.array(p, dtype=np.int64)


def lobster_series(n=N):
    """l[m] = number of unlabelled lobsters on m vertices, modulo MOD."""
    P = partition_series(n)
    ones = np.ones(n + 1, dtype=np.int64)          # 1/(1-x)
    g_end = (P - ones) % MOD                       # attachments with a broom

    # Core path with s >= 2 vertices: (all sequences + palindromes) / 2.
    xP = np.zeros(n + 1, dtype=np.int64)
    xP[1:] = P[:-1]
    denom = (-xP) % MOD
    denom[0] = 1                                   # 1 - xP(x)
    num_a = np.zeros(n + 1, dtype=np.int64)
    num_a[2:] = conv(g_end, g_end, n - 2)          # x^2 G_end^2
    series_a = conv(num_a, series_inv(denom, n), n)

    g_end2 = np.zeros(n + 1, dtype=np.int64)       # G_end(x^2)
    g_end2[::2] = g_end[:n // 2 + 1]
    p2 = np.zeros(n + 1, dtype=np.int64)           # P(x^2)
    p2[::2] = P[:n // 2 + 1]
    denom2 = np.zeros(n + 1, dtype=np.int64)
    denom2[0] = 1
    denom2[2:] = (-p2[:-2]) % MOD                  # 1 - x^2 P(x^2)
    one_plus = np.zeros(n + 1, dtype=np.int64)     # 1 + xP(x)
    one_plus[0] = 1
    one_plus[1:] = (one_plus[1:] + P[:-1]) % MOD
    num_b = conv(g_end2, one_plus, n)
    num_b = np.roll(num_b, 2)
    num_b[:2] = 0                                  # x^2 G_end(x^2)(1+xP(x))
    series_b = conv(num_b, series_inv(denom2, n), n)

    # Core a single vertex: attachments with at least two brooms.
    tmp = (P - ones) % MOD
    for m in range(2, n + 1):
        tmp[m] = (tmp[m] - (m - 1)) % MOD          # subtract x^2/(1-x)^2
    core_one = np.zeros(n + 1, dtype=np.int64)
    core_one[1:] = tmp[:-1]

    # Empty core: K1, K2, stars, and double-stars.
    empty = np.zeros(n + 1, dtype=np.int64)
    for m in range(1, n + 1):
        empty[m] = 1 if m <= 3 else (m - 2) // 2 + 1

    half = pow(2, -1, MOD)
    return (empty + core_one + (series_a + series_b) * half) % MOD


def _dot_mod(a, b):
    """Dot product modulo MOD, splitting into 15-bit halves for int64."""
    a0, a1 = a & 32767, a >> 15
    b0, b1 = b & 32767, b >> 15
    return (int(np.dot(a0, b0))
            + 32768 * (int(np.dot(a0, b1)) + int(np.dot(a1, b0)))
            + 32768 ** 2 * int(np.dot(a1, b1))) % MOD


def solve(n=N):
    lobsters = lobster_series(n)
    # Forest transform: if F = prod_m (1-x^m)^(-l_m) then
    # F'/F = sum_m (sum_{d|m} d*l_d) x^(m-1).
    div_sum = np.zeros(n + 1, dtype=np.int64)
    for d in range(1, n + 1):
        if lobsters[d]:
            div_sum[d::d] = (div_sum[d::d] + d * lobsters[d]) % MOD
    forest = np.zeros(n + 1, dtype=np.int64)
    forest[0] = 1
    for m in range(1, n + 1):
        forest[m] = _dot_mod(div_sum[1:m + 1],
                             forest[m - 1::-1]) * pow(m, -1, MOD) % MOD
    return int(forest[n])


if __name__ == "__main__":
    print(solve())

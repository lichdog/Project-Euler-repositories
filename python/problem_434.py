"""Problem 434: Sum over m, n <= 100 of ways to brace an m by n grid rigid, modulo 1000000033.
https://projecteuler.net/problem=434
Approach: A braced grid is rigid exactly when the bipartite graph between its rows and columns (braced cells as edges) is connected; counting connected labelled bipartite graphs by the component of a fixed row gives a two-dimensional convolution, solved in increasing order with NumPy.
"""
import numpy as np

MOD = 1_000_000_033

def rigid_table(limit):
    # A[m][n] = R(m, n) / ((m-1)! n!), B[p][q] = 2^(pq) / (p! q!),
    # C[m][n] = 2^(mn) / ((m-1)! n!), and A * B = C (2D convolution).
    fact = [1] * (limit + 1)
    for i in range(1, limit + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (limit + 1)
    inv_fact[limit] = pow(fact[limit], MOD - 2, MOD)
    for i in range(limit, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    pow2 = [pow(2, i, MOD) for i in range(limit * limit + 1)]
    b = np.zeros((limit + 1, limit + 1), dtype=np.int64)
    c = np.zeros((limit + 1, limit + 1), dtype=np.int64)
    for p in range(limit + 1):
        for q in range(limit + 1):
            b[p, q] = pow2[p * q] * inv_fact[p] % MOD * inv_fact[q] % MOD
            if p >= 1:
                c[p, q] = pow2[p * q] * inv_fact[p - 1] % MOD * inv_fact[q] % MOD
    a = np.zeros((limit + 1, limit + 1), dtype=np.int64)
    for total in range(1, 2 * limit + 1):
        for m in range(1, limit + 1):
            n = total - m
            if n < 0 or n > limit:
                continue
            # Sum over proper sub-rectangles (i, j) != (m, n), i >= 1.
            sub = a[1:m + 1, :n + 1]
            # kernel[i-1, j] = B[m-i][n-j]
            kernel = b[np.arange(m - 1, -1, -1)[:, None], np.arange(n, -1, -1)[None, :]]
            conv = int(np.sum(sub * kernel % MOD) % MOD)
            # The (m, n) term itself is A[m][n] * B[0][0] = A[m][n], and
            # a[m, n] is still zero in sub, so conv is the proper part.
            a[m, n] = (c[m, n] - conv) % MOD
    r = np.zeros((limit + 1, limit + 1), dtype=np.int64)
    for m in range(1, limit + 1):
        for n in range(limit + 1):
            r[m, n] = a[m, n] * fact[m - 1] % MOD * fact[n] % MOD
    return r

def solve():
    r = rigid_table(100)
    return int(np.sum(r[1:, 1:]) % MOD)

if __name__ == "__main__":
    print(solve())

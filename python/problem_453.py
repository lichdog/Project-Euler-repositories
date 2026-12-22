"""Problem 453: Number of simple quadrilaterals with vertices in a 12345 by 6789 lattice grid, modulo 135707531.
https://projecteuler.net/problem=453
Approach: A four-point set contributes 1 quadrilateral if convex, 3 if one point lies inside the triangle formed by the others, and 0 if three are collinear.  Hence Q=C(N,4)-D+2I, where D counts four-point sets containing a collinear triple and I is the sum of interior lattice points over all grid triangles.  Pick's theorem expresses I through the total triangle area and boundary-point counts; the boundary and collinearity terms are sums over displacement vectors involving gcd(dx,dy), and the total doubled area is a polynomial in m and n minus one third of the corresponding gcd-squared displacement sum.  All displacement sums are evaluated modulo the required modulus in NumPy chunks.
Answer: {ans}
"""
import numpy as np

MOD = 135707531
_AREA_COEF = {
    (1, 1): (17, 108), (2, 1): (19, 54), (2, 2): (335, 432),
    (3, 1): (7, 27), (3, 2): (61, 108), (3, 3): (11, 27),
    (4, 1): (7, 108), (4, 2): (61, 432), (4, 3): (11, 108),
    (4, 4): (11, 432),
}

def _displacement_sums(m, n):
    """S1, S2 over all nonzero displacements, and G over dx,dy>0, mod MOD."""
    dy = np.arange(n + 1, dtype=np.int64)
    col_weighted = (n - dy + 1) * np.where(dy == 0, 1, 2)
    col_plain = n - dy + 1
    s1 = s2 = g_sum = 0
    chunk = 200
    for start in range(0, m + 1, chunk):
        dx = np.arange(start, min(start + chunk, m + 1), dtype=np.int64)
        g = np.gcd(dx[:, None], dy[None, :])
        g2 = g * g
        row_weighted = (m - dx + 1) * np.where(dx == 0, 1, 2)
        placements = (row_weighted[:, None] * col_weighted[None, :]) % MOD
        s1 = (s1 + int(np.sum(placements * g % MOD))) % MOD
        s2 = (s2 + int(np.sum(placements * g2 % MOD))) % MOD
        plain = (m - dx + 1)[:, None] * col_plain[None, :]
        first = 1 if start == 0 else 0
        g_sum = (g_sum + int(np.sum(plain[first:, 1:] * g2[first:, 1:] % MOD))) % MOD
    # Remove the zero displacement from S1 and S2.
    zero = (m + 1) * (n + 1) % MOD
    # gcd(0,0) is taken as 0 by numpy, so it contributed nothing already.
    return s1, s2, g_sum

def solve(m=12345, n=6789):
    big_n = (m + 1) * (n + 1)
    s1, s2, g_sum = _displacement_sums(m, n)
    s0 = (big_n * big_n - big_n) % MOD
    two_area = 0
    for (i, j), (num, den) in _AREA_COEF.items():
        term = pow(m, i, MOD) * pow(n, j, MOD) % MOD
        if i != j:
            term = (term + pow(m, j, MOD) * pow(n, i, MOD)) % MOD
        two_area = (two_area + num * term * pow(den, -1, MOD)) % MOD
    two_area = (two_area - g_sum * pow(3, -1, MOD)) % MOD
    comb4 = big_n * (big_n - 1) * (big_n - 2) * (big_n - 3) // 24
    comb3 = big_n * (big_n - 1) * (big_n - 2) // 6
    result = (comb4 + 2 * comb3) % MOD
    result = (result + two_area) % MOD
    result = (result + (big_n + 2) * s0 % MOD * pow(2, -1, MOD)) % MOD
    result = (result - (4 * big_n + 7) * s1 % MOD * pow(4, -1, MOD)) % MOD
    result = (result + 7 * s2 % MOD * pow(4, -1, MOD)) % MOD
    return result % MOD

if __name__ == "__main__":
    print(solve())

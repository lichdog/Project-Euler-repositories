"""Self-intersections summed over all star polygons on n points.

https://projecteuler.net/problem=842

Star polygons are undirected Hamiltonian cycles in K_n.  By linearity, sum
over interior intersection points P of the complete diagonal arrangement:
if r diagonals pass through P (they form a matching), the number of
Hamiltonian cycles using at least two of them is, by inclusion-exclusion,
    f_n(r) = sum_{j>=2} (-1)^j (j-1) C(r,j) 2^(j-1) (n-j-1)!.
It remains to find the multiplicities r.  Crossing diagonal pairs are
quadruples a<b<c<d; their intersection is computed exactly in two finite
fields F_P with P = 1 (mod n), placing vertices at powers of a primitive
n-th root of unity g and solving the chord equations
z + ac*w = a + c, z + bd*w = b + d for (z, w).  Sorting the resulting keys
groups crossings by intersection point; a run of length C(r,2) gives r.
A C helper does the crossing enumeration and sorting for n = 3..60.

Answer: 885226002
"""
import math
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static const uint64_t MOD = 1000000007ULL;
typedef struct { uint32_t z1, w1, z2, w2; } Key;
static int cmp_key(const void *a, const void *b) {
    const Key *x = a, *y = b;
    if (x->z1 != y->z1) return x->z1 < y->z1 ? -1 : 1;
    if (x->w1 != y->w1) return x->w1 < y->w1 ? -1 : 1;
    if (x->z2 != y->z2) return x->z2 < y->z2 ? -1 : 1;
    if (x->w2 != y->w2) return x->w2 < y->w2 ? -1 : 1;
    return 0;
}
static uint64_t powmod(uint64_t a, uint64_t e, uint64_t mod) {
    uint64_t r = 1;
    while (e) { if (e & 1) r = r * a % mod; a = a * a % mod; e >>= 1; }
    return r;
}
static void intersect(int n, uint64_t P, uint64_t g,
                      const int *quad, uint32_t *z_out, uint32_t *w_out,
                      const uint64_t *zpow, const uint64_t *zinv,
                      const uint64_t *inv_delta) {
    int a = quad[0], b = quad[1], c = quad[2], d = quad[3];
    uint64_t A = zpow[a], B = zpow[b], C = zpow[c], D = zpow[d];
    int64_t num = (int64_t)A + C - B - D;
    num %= (int64_t)P; if (num < 0) num += P;
    int delta = (a + c - b - d) % n; if (delta < 0) delta += n;
    uint64_t denom_inv = zinv[(b + d) % n] * inv_delta[delta] % P;
    uint64_t w = (uint64_t)num * denom_inv % P;
    uint64_t ac = zpow[(a + c) % n];
    int64_t z = (int64_t)((A + C) % P) - (int64_t)(ac * w % P);
    z %= (int64_t)P; if (z < 0) z += P;
    *z_out = (uint32_t)z;
    *w_out = (uint32_t)w;
}
int main(int argc, char **argv) {
    /* factorials and binomials modulo MOD */
    uint64_t fact[64]; fact[0] = 1;
    for (int i = 1; i < 64; i++) fact[i] = fact[i - 1] * i % MOD;
    static uint64_t binom[64][64];
    for (int i = 0; i < 64; i++) {
        binom[i][0] = binom[i][i] = 1;
        for (int j = 1; j < i; j++)
            binom[i][j] = (binom[i - 1][j - 1] + binom[i - 1][j]) % MOD;
    }
    for (int arg = 1; arg + 4 < argc; arg += 5) {
        int n = atoi(argv[arg]);
        uint64_t P[2], g[2];
        P[0] = strtoull(argv[arg + 1], NULL, 10);
        g[0] = strtoull(argv[arg + 2], NULL, 10);
        P[1] = strtoull(argv[arg + 3], NULL, 10);
        g[1] = strtoull(argv[arg + 4], NULL, 10);
        uint64_t zpow[2][64], zinv[2][64], inv_delta[2][64];
        for (int s = 0; s < 2; s++) {
            zpow[s][0] = 1;
            for (int i = 1; i < n; i++) zpow[s][i] = zpow[s][i - 1] * g[s] % P[s];
            uint64_t ginv = powmod(g[s], P[s] - 2, P[s]);
            zinv[s][0] = 1;
            for (int i = 1; i < n; i++) zinv[s][i] = zinv[s][i - 1] * ginv % P[s];
            inv_delta[s][0] = 0;
            for (int d = 1; d < n; d++) {
                uint64_t v = (zpow[s][d] + P[s] - 1) % P[s];
                inv_delta[s][d] = powmod(v, P[s] - 2, P[s]);
            }
        }
        long long ncross = 1;
        for (int i = 0; i < 4; i++) ncross = ncross * (n - i) / (i + 1);
        Key *keys = malloc(ncross * sizeof(Key));
        long long idx = 0;
        for (int a = 0; a < n; a++)
        for (int b = a + 1; b < n; b++)
        for (int c = b + 1; c < n; c++)
        for (int d = c + 1; d < n; d++) {
            int quad[4] = {a, b, c, d};
            intersect(n, P[0], g[0], quad, &keys[idx].z1, &keys[idx].w1,
                      zpow[0], zinv[0], inv_delta[0]);
            intersect(n, P[1], g[1], quad, &keys[idx].z2, &keys[idx].w2,
                      zpow[1], zinv[1], inv_delta[1]);
            idx++;
        }
        qsort(keys, ncross, sizeof(Key), cmp_key);
        uint64_t total = 0;
        long long i = 0;
        while (i < ncross) {
            long long j = i;
            while (j < ncross && cmp_key(&keys[i], &keys[j]) == 0) j++;
            long long run = j - i;
            int r = 2;
            while (r * (r - 1) / 2 < run) r++;
            /* f_n(r) */
            int64_t contrib = 0;
            int jmax = r < n / 2 ? r : n / 2;
            for (int jj = 2; jj <= jmax; jj++) {
                uint64_t term = (jj - 1) * binom[r][jj] % MOD;
                term = term * powmod(2, jj - 1, MOD) % MOD;
                term = term * fact[n - jj - 1] % MOD;
                if (jj % 2 == 0) contrib += term; else contrib -= term;
            }
            total = (total + (uint64_t)((contrib % (int64_t)MOD + MOD) % MOD)) % MOD;
            i = j;
        }
        free(keys);
        printf("%llu\n", (unsigned long long)total);
        fflush(stdout);
    }
    return 0;
}
"""


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 7, 61):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def field_params(n, start):
    """Prime P = 1 (mod n) near start, and a primitive n-th root mod P."""
    t = start // n
    while True:
        p = n * t + 1
        if is_prime(p):
            break
        t -= 1
    factors = prime_factors(p - 1)
    prim = 2
    while any(pow(prim, (p - 1) // q, p) == 1 for q in factors):
        prim += 1
    g = pow(prim, (p - 1) // n, p)
    assert pow(g, n, p) == 1
    for q in prime_factors(n):
        assert pow(g, n // q, p) != 1
    return p, g


def solve():
    args = []
    for n in range(3, 61):
        p1, g1 = field_params(n, 1_000_000_000)
        p2, g2 = field_params(n, 900_000_000)
        args += [str(n), str(p1), str(g1), str(p2), str(g2)]
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe] + args, capture_output=True, text=True,
                             check=True)
    values = [int(line) for line in out.stdout.split()]
    assert values[5 - 3] == 20
    assert values[8 - 3] == 14640
    ans = sum(values) % 1_000_000_007
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

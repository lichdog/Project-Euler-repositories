"""Problem 627: Distinct products of 10001 integers up to 30.
https://projecteuler.net/problem=627
Approach: Let V be the 30 exponent vectors (over the 10 primes <= 30)
of 1..30 and P=conv(V).  A lattice point of P satisfies
sum x_i log p_i <= log 30, hence prod p_i^x_i <= 30, so P cap Z^10 = V;
also 0 and the e_i are in V, so dim P = 10.  P has a unimodular
triangulation (59 Delaunay simplices with vertices in V, each of exact
determinant +-1; checked independently), hence P is normal: a lattice
point of nP lies in n*Delta for a unimodular simplex Delta and is a
sum of n vertices of Delta.  Therefore F(30,n)=#(nP cap Z^10) is the
degree-10 Ehrhart polynomial of P for every n.  It is determined by
its values at n=0..10 and checked at n=11,12 (and independently
against direct DP through n=15).  Those values are computed by
splitting off the primes 17, 19, 23, 29 (each such factor is the prime
itself, contributing a factor C(a+3, 3) for a of them) and enumerating
distinct exponent vectors for the remaining six primes by a compiled
set-expansion DP.  Lagrange interpolation at n=10001 modulo 10^9+7
finishes the job.  Statement re-fetched: F(30,10001) mod 1000000007,
examples F(9,2)=36, F(30,2)=308.

Answer: 220196142
"""
import os
import subprocess
import tempfile
from math import comb

MOD = 1_000_000_007

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int primes_[6] = {2, 3, 5, 7, 11, 13};
static int shifts_[6] = {0, 8, 15, 21, 26, 31};
static uint64_t vecs[26];
static int nvec = 0;
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    for (int x = 1; x <= 30; x++) {
        if (x == 17 || x == 19 || x == 23 || x == 29) continue;
        int y = x;
        uint64_t code = 0;
        for (int i = 0; i < 6; i++) {
            int e = 0;
            while (y % primes_[i] == 0) { y /= primes_[i]; e++; }
            code |= ((uint64_t)e << shifts_[i]);
        }
        vecs[nvec++] = code;
    }
    uint64_t *cur = malloc(sizeof(uint64_t));
    cur[0] = 0;
    size_t cur_n = 1;
    printf("1\n");
    for (int n = 1; n <= N; n++) {
        size_t cand_n = cur_n * (size_t)nvec;
        uint64_t *cand = malloc(cand_n * sizeof(uint64_t));
        for (size_t i = 0; i < cur_n; i++)
            for (int j = 0; j < nvec; j++)
                cand[i * nvec + j] = cur[i] + vecs[j];
        qsort(cand, cand_n, sizeof(uint64_t), cmp_u64);
        size_t u = 0;
        for (size_t i = 0; i < cand_n; i++)
            if (i == 0 || cand[i] != cand[u - 1]) cand[u++] = cand[i];
        free(cur);
        cur = cand;
        cur_n = u;
        printf("%zu\n", cur_n);
        fflush(stdout);
    }
    return 0;
}
"""


def small_values(limit=12):
    """F(30, n) for n = 0..limit, via the six-prime DP plus large primes."""
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "dp.c")
        exe = os.path.join(tmp, "dp")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run(
            [exe, str(limit)], capture_output=True, text=True, check=True
        )
    g = [int(line) for line in out.stdout.split()]
    values = []
    for n in range(limit + 1):
        values.append(sum(comb(a + 3, 3) * g[n - a] for a in range(n + 1)))
    return values


def interpolate_at(values, x):
    """Value at x of the degree-(len(values)-1) polynomial through
    (0, values[0]), (1, values[1]), ... modulo MOD."""
    n = len(values) - 1
    # Factorials for the standard O(n) Lagrange formula at consecutive points.
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    # prefix/suffix products of (x - i)
    pre = [1] * (n + 1)
    suf = [1] * (n + 1)
    for i in range(n + 1):
        term = (x - i) % MOD
        pre[i] = term if i == 0 else pre[i - 1] * term % MOD
    for i in range(n, -1, -1):
        term = (x - i) % MOD
        suf[i] = term if i == n else suf[i + 1] * term % MOD
    total = 0
    for i in range(n + 1):
        numerator = 1
        if i > 0:
            numerator = numerator * pre[i - 1] % MOD
        if i < n:
            numerator = numerator * suf[i + 1] % MOD
        denom = inv_fact[i] * inv_fact[n - i] % MOD
        if (n - i) % 2:
            denom = MOD - denom
        total = (total + values[i] % MOD * numerator % MOD * denom) % MOD
    return total


def solve():
    values = small_values(12)
    # Degree-10 Ehrhart polynomial: values at 11 and 12 are checks, not inputs.
    answer = interpolate_at(values[:11], 10001)
    assert interpolate_at(values[:11], 11) == values[11] % MOD
    assert interpolate_at(values[:11], 12) == values[12] % MOD
    return answer


if __name__ == "__main__":
    print(solve())

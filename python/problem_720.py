"""Rank of the first unpredictable permutation of size 2^25.

https://projecteuler.net/problem=720

A permutation has no three-term arithmetic progression as a
subsequence exactly when, for every value b, each symmetric pair
b-d, b+d lies on the same side of b in the permutation.  For
N = 2^k the lexicographically first such permutation P_k is built
recursively: with Q = P_{k-1} of size m = N/2,
    P_k = [2Q_1-1, ..., 2Q_{m-1}-1, 2, 2m-1, 2Q_2, ..., 2Q_m]
(starting from P_2 = [1, 3, 2, 4]); the odd and even subsequences are
both copies of Q, and the interleaving is forced by the symmetric-pair
condition at the smallest values.  The Lehmer code transforms just as
explicitly: odd positions 2Q_i-1 (i < m) have Lehmer digit
(Q_i - 1) + l_i where l_i is Q's Lehmer digit, the entries 2 and
2m-1 have digits 0 and m-2, and even positions 2Q_s (s >= 2) keep
digit l_s.  A C helper builds the permutation and its Lehmer code by
repeated doubling up to 2^25 and evaluates
rank = 1 + sum_i L_i (N-1-i)! modulo 1,000,000,007.

Answer: 688081048
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static const uint64_t MOD = 1000000007ULL;
static uint64_t barrett_mu;
static inline uint64_t mulmod(uint64_t a, uint64_t b) {
    /* a < MOD, b < 2^25 (or vice versa): product < 2^55. */
    uint64_t p = a * b;
    uint64_t q = (uint64_t)(((unsigned __int128)p * barrett_mu) >> 64);
    uint64_t r = p - q * MOD;
    while (r >= MOD) r -= MOD;
    return r;
}
static uint64_t rank_of(const uint32_t *lehmer, int n) {
    uint64_t ans = 1, fact = 1;
    for (int i = n - 1; i >= 0; i--) {
        ans += mulmod(fact, lehmer[i]);
        if (ans >= (1ULL << 62)) ans %= MOD;
        fact = mulmod(fact, (uint64_t)(n - i));
    }
    return ans % MOD;
}
int main(void) {
    barrett_mu = (uint64_t)(((unsigned __int128)1 << 64) / MOD);
    const int targets[4] = {4, 8, 32, 1 << 25};
    int ti = 0;
    int m = 4;
    uint32_t *perm = malloc(m * sizeof(uint32_t));
    uint32_t *lehmer = malloc(m * sizeof(uint32_t));
    perm[0] = 1; perm[1] = 3; perm[2] = 2; perm[3] = 4;
    lehmer[0] = 0; lehmer[1] = 1; lehmer[2] = 0; lehmer[3] = 0;
    while (1) {
        if (ti < 4 && m == targets[ti]) {
            printf("%llu\n", (unsigned long long)rank_of(lehmer, m));
            ti++;
            if (m == targets[3]) break;
        }
        int n = 2 * m;
        uint32_t *nperm = malloc(n * sizeof(uint32_t));
        uint32_t *nlehmer = malloc(n * sizeof(uint32_t));
        for (int i = 0; i < m - 1; i++) {
            nperm[i] = 2 * perm[i] - 1;
            nlehmer[i] = (perm[i] - 1) + lehmer[i];
        }
        nperm[m - 1] = 2;     nlehmer[m - 1] = 0;
        nperm[m] = 2 * m - 1; nlehmer[m] = m - 2;
        for (int s = 1; s < m; s++) {
            nperm[m + s] = 2 * perm[s];
            nlehmer[m + s] = lehmer[s];
        }
        free(perm); free(lehmer);
        perm = nperm; lehmer = nlehmer; m = n;
    }
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], capture_output=True, text=True, check=True)
    values = [int(x) for x in out.stdout.split()]
    assert values[0] == 3
    assert values[1] == 2295
    assert values[2] == 641839205
    return values[3]


if __name__ == "__main__":
    print(solve())

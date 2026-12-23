"""Problem 976: Number of strip-length tuples (up to 10^7 strips, lengths up to 10^7) for which the first player wins the symbol-and-colour game, modulo 1234567891.
Approach: Classify strips by type: lengths 1 mod 4 are type A, lengths 3 mod 4 share one type, and each even length is its own type. If a is the number of type-A strips and r the number of non-A types occurring an odd number of times, the first player wins exactly when (a odd) XOR (r even and positive); this matches brute-force game analysis for all small tuples and both given values P(2,4) = 7 and P(5,10) = 901. Counting such multisets uses roots-of-unity filters: with T the total number of multisets, S the signed count weighted by (-1)^(a+r), and R0 the signed count over r = 0, the answer is (T + S)/2 - R0, each piece evaluated modulo the prime 1234567891 by factorials and O(N) recurrences in an embedded C helper.
Answer: 675608326
Link: https://projecteuler.net/problem=976
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static const long long MOD = 1234567891LL;

static long long modpow(long long a, long long e) {
    long long r = 1;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}

int main(void) {
    const long long N = 10000000LL, K = 10000000LL;
    /* Factorials at N/2, 3N/4, N, 5N/4, 2N. */
    long long pts[5] = {N / 2, 3 * N / 4, N, 5 * N / 4, 2 * N};
    long long fact[5], f = 1;
    int pi = 0;
    for (long long i = 1; i <= 2 * N; i++) {
        f = f * i % MOD;
        if (pi < 5 && i == pts[pi]) fact[pi++] = f;
    }
    /* T = C(N + K, K) = C(2N, N). */
    long long T = fact[4] * modpow(fact[2], MOD - 2) % MOD
                  * modpow(fact[2], MOD - 2) % MOD;
    /* Binomial C(5N/4, N/2) for the r = 0 term. */
    long long binom = fact[3] * modpow(fact[0], MOD - 2) % MOD
                      * modpow(fact[1], MOD - 2) % MOD;
    /* Modular inverses 1..K+1. */
    uint32_t *inv = malloc((K + 2) * sizeof(uint32_t));
    inv[1] = 1;
    for (long long i = 2; i <= K + 1; i++)
        inv[i] = (uint32_t)(MOD - (MOD / i) * inv[MOD % i] % MOD);
    /* S = sum_{k=0}^K (-1)^k C(N+k-1, k), the coefficient sum of (1+x)^-N. */
    long long term = 1, S = 1;
    for (long long k = 0; k < K; k++) {
        term = term * ((N + k) % MOD) % MOD * inv[k + 1] % MOD;
        term = (MOD - term) % MOD;
        S += term;
        if (S >= MOD) S -= MOD;
    }
    /* Coefficients g_k of (1+x)^-N (1-x)^(-N/2), summed to K, via
       (1-x^2) g' = (-N/2 + 3Nx/2) g. */
    long long g_prev = 1;
    long long g_cur = MOD - N / 2;
    long long sumg = (g_prev + g_cur) % MOD;
    for (long long k = 1; k < K; k++) {
        long long rhs = (MOD - N / 2) * g_cur % MOD;
        rhs = (rhs + ((k - 1 + 3 * N / 2) % MOD) * g_prev) % MOD;
        long long g_next = rhs * inv[k + 1] % MOD;
        sumg += g_next;
        if (sumg >= MOD) sumg -= MOD;
        g_prev = g_cur;
        g_cur = g_next;
    }
    long long inv2 = (MOD + 1) / 2;
    long long R0 = (binom + sumg) % MOD * inv2 % MOD;
    long long win = (T + S) % MOD * inv2 % MOD;
    win = (win - R0 + MOD) % MOD;
    printf("%lld\n", win);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

"""Problem 635: Subset sums over primes up to 10^8.
https://projecteuler.net/problem=635
Approach: For an odd prime p, roots-of-unity filtering gives
A_q(p) = (C(qp, p) + (p-1)q) / p, because the non-trivial character sums
contribute q each.  The prime 2 is handled directly.  A compiled helper
sieves the primes up to 10^8, runs one factorial pass up to 3*10^8 recording
factorials at p, 2p and 3p, and then sums the two binomial terms modulo
1000000009 in parallel.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#ifdef _OPENMP
#include <omp.h>
#endif
static const long long MOD = 1000000009LL;
static long long modpow(long long a, long long e) {
    long long r = 1;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
int main(int argc, char **argv) {
    int L = atoi(argv[1]);
    /* Sieve odd numbers up to L. */
    int half = L / 2 + 1;
    unsigned char *comp = calloc(half, 1);
    for (int i = 3; 1LL * i * i <= L; i += 2) {
        if (!comp[i / 2]) {
            for (int j = i * i; j <= L; j += 2 * i) comp[j / 2] = 1;
        }
    }
    int *primes = malloc(sizeof(int) * 6000000);
    int pi = 0;
    if (L >= 2) primes[pi++] = 2;
    for (int i = 3; i <= L; i += 2) if (!comp[i / 2]) primes[pi++] = i;
    free(comp);
    uint32_t *fact_p = malloc(sizeof(uint32_t) * pi);
    uint32_t *fact_2p = malloc(sizeof(uint32_t) * pi);
    uint32_t *fact_3p = malloc(sizeof(uint32_t) * pi);
    long long fact = 1;
    int i1 = 0, i2 = 0, i3 = 0;
    int limit = 3 * L;
    for (int n = 1; n <= limit; n++) {
        fact = fact * n % MOD;
        if (i1 < pi && primes[i1] == n) fact_p[i1++] = (uint32_t)fact;
        if (i2 < pi && 2LL * primes[i2] == n) fact_2p[i2++] = (uint32_t)fact;
        if (i3 < pi && 3LL * primes[i3] == n) fact_3p[i3++] = (uint32_t)fact;
    }
    long long sum2 = 0, sum3 = 0;
    /* p = 2: A_2(2) = 2, A_3(2) = 6. */
    if (L >= 2) { sum2 += 2; sum3 += 6; }
    #pragma omp parallel for reduction(+:sum2,sum3) schedule(static)
    for (int i = 1; i < pi; i++) {
        long long p = primes[i];
        long long fp = fact_p[i];
        long long inv_den2 = modpow(fp * fp % MOD * p % MOD, MOD - 2);
        long long c2 = fact_2p[i] * inv_den2 % MOD;
        long long inv_p = inv_den2 * fp % MOD * fp % MOD;
        long long a2 = (c2 + 2 - 2 * inv_p) % MOD;
        long long inv_den3 = modpow(fp * fact_2p[i] % MOD * p % MOD, MOD - 2);
        long long c3 = fact_3p[i] * inv_den3 % MOD;
        long long a3 = (c3 + 3 - 3 * inv_p) % MOD;
        sum2 += a2;
        sum3 += a3;
    }
    sum2 %= MOD; if (sum2 < 0) sum2 += MOD;
    sum3 %= MOD; if (sum3 < 0) sum3 += MOD;
    printf("%lld %lld %lld\n", sum2, sum3, (sum2 + sum3) % MOD);
    return 0;
}
"""


def sums(limit):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(
            ["gcc", "-O2", "-fopenmp", "-o", exe, src], check=True
        )
        out = subprocess.run(
            [exe, str(limit)], capture_output=True, text=True, check=True
        )
    return tuple(int(x) for x in out.stdout.split())


def solve():
    return sums(10**8)[2]


if __name__ == "__main__":
    print(solve())

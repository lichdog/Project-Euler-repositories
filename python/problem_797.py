"""Sum of cyclogenic polynomials evaluated at 2.

https://projecteuler.net/problem=797

Approach: a monic divisor of x^n - 1 is a product of distinct cyclotomic
factors Phi_d(x) for d | n, and it is n-cyclogenic iff the lcm of the
indices used is n.  Hence, with A(n) = prod_{d|n} (1 + Phi_d(2)),
P_n(2) = sum_{d|n} mu(n/d) A(d) by Möbius inversion, and
Q_N(2) = sum_{m<=N} A(m) M(floor(N/m)) where M is the Mertens function.
Phi_d(2) modulo 1,000,000,007 is computed from
Phi_d(2) = prod_{e|d} (2^e - 1)^mu(d/e)
(the modulus never divides Phi_d(2) for d <= 10^7, since the order of 2
modulo 1,000,000,007 is 500000003), A(m) by a divisor sieve, and mu by a
linear sieve; all of this is done by an embedded C helper.

Answer: 47722272
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const long long MOD = 1000000007LL;
static long long modpow(long long a, long long e) {
    long long r = 1;
    while (e) { if (e & 1) r = r * a % MOD; a = a * a % MOD; e >>= 1; }
    return r;
}
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    int *mu = malloc((N + 1) * sizeof(int));
    int *primes = malloc((N + 1) * sizeof(int));
    char *comp = calloc(N + 1, 1);
    int np = 0;
    mu[0] = 0; if (N >= 1) mu[1] = 1;
    for (int i = 2; i <= N; i++) {
        if (!comp[i]) { primes[np++] = i; mu[i] = -1; }
        for (int j = 0; j < np; j++) {
            long long p = primes[j];
            if (i * p > N) break;
            comp[i * p] = 1;
            if (i % p == 0) { mu[i * p] = 0; break; }
            mu[i * p] = -mu[i];
        }
    }
    int *mertens = malloc((N + 1) * sizeof(int));
    mertens[0] = 0;
    for (int i = 1; i <= N; i++) mertens[i] = mertens[i - 1] + mu[i];

    // val[d] = 2^d - 1 (mod MOD), and batch inverses
    int *val = malloc((N + 1) * sizeof(int));
    int *invval = malloc((N + 1) * sizeof(int));
    long long pow2 = 1;
    for (int d = 1; d <= N; d++) { pow2 = pow2 * 2 % MOD; val[d] = (int)((pow2 + MOD - 1) % MOD); }
    int *prefix = malloc((N + 1) * sizeof(int));
    prefix[0] = 1;
    for (int d = 1; d <= N; d++) prefix[d] = (int)(prefix[d - 1] * (long long)val[d] % MOD);
    long long inv = modpow(prefix[N], MOD - 2);
    for (int d = N; d >= 1; d--) {
        invval[d] = (int)(inv * prefix[d - 1] % MOD);
        inv = inv * val[d] % MOD;
    }
    free(prefix);

    // Phi[n] = prod_{d|n} val[d]^mu(n/d)
    int *Phi = malloc((N + 1) * sizeof(int));
    for (int i = 0; i <= N; i++) Phi[i] = 1;
    for (int d = 1; d <= N; d++) {
        long long v = val[d], iv = invval[d];
        for (int k = 1, n = d; n <= N; k++, n += d) {
            if (mu[k] == 1) Phi[n] = (int)(Phi[n] * v % MOD);
            else if (mu[k] == -1) Phi[n] = (int)(Phi[n] * iv % MOD);
        }
    }
    free(val); free(invval);

    // A[m] = prod_{d|m} (1 + Phi[d])
    int *A = malloc((N + 1) * sizeof(int));
    for (int i = 0; i <= N; i++) A[i] = 1;
    for (int d = 1; d <= N; d++) {
        long long f = Phi[d] + 1;
        if (f >= MOD) f -= MOD;
        for (int m = d; m <= N; m += d) A[m] = (int)(A[m] * f % MOD);
    }
    free(Phi);

    long long total = 0;
    for (int m = 1; m <= N; m++) {
        total = (total + A[m] * (long long)mertens[N / m]) % MOD;
    }
    total %= MOD; if (total < 0) total += MOD;
    printf("%lld\n", total);
    return 0;
}
"""


def Q(N: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "cyclo.c")
        exe = os.path.join(td, "cyclo")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(N)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = Q(10**7)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

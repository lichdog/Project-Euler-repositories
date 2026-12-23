"""Problem 908: Number of clock sequences with period at most 10^4, modulo 1111211113.
Approach: A periodic sequence with period-block sum A and prefix-sum set P modulo A is a clock sequence iff P contains every triangular-number residue modulo A. If r(A) is the number of such residues (multiplicative, computed from prime powers), the number of pairs (A,P) with |P|=p is T_p = sum_A binom(A-r(A), p-r(A)); each sequence of minimal period d contributes to T_p exactly when d divides p, so Mobius inversion over divisors gives the count. The sum over A (bounded by 1.5e6 since r(A)<=10^4 forces the odd part of A to have at most six prime factors with density bounded below) is evaluated by an embedded C loop.
Answer: 451822602
Link: https://projecteuler.net/problem=908
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static const int64_t MOD = 1111211113LL;
static int64_t modpow(int64_t a, int64_t e) {
    int64_t r = 1;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 10000;
    int MAXA = 1500000;
    int *spf = calloc(MAXA + 1, sizeof(int));
    for (int i = 2; i <= MAXA; i++) {
        if (!spf[i]) {
            spf[i] = i;
            if ((int64_t)i * i <= MAXA)
                for (int64_t j = (int64_t)i * i; j <= MAXA; j += i)
                    if (!spf[j]) spf[j] = i;
        }
    }
    spf[1] = 1;
    int64_t *T = calloc(N + 1, sizeof(int64_t));
    int64_t *inv = malloc((N + 2) * sizeof(int64_t));
    for (int i = 1; i <= N + 1; i++) inv[i] = modpow(i, MOD - 2);
    for (int A = 1; A <= MAXA; A++) {
        int x = A;
        long long r = 1;
        while (x > 1) {
            int p = spf[x];
            int e = 0;
            while (x % p == 0) { x /= p; e++; }
            long long rp;
            if (p == 2) {
                rp = 1LL << e;
            } else if (e == 1) {
                rp = (p + 1) / 2;
            } else {
                long long r0 = 1, r1 = (p + 1) / 2, pp = p;
                for (int i = 2; i <= e; i++) {
                    long long ri = pp * (p - 1) / 2 + r0;
                    r0 = r1; r1 = ri; pp *= p;
                }
                rp = r1;
            }
            r *= rp;
            if (r > N) break;
        }
        if (r > N) continue;
        int M = A - (int)r;
        int Emax = M < N - (int)r ? M : N - (int)r;
        int64_t term = 1;
        for (int extra = 0; extra <= Emax; extra++) {
            T[r + extra] += term;
            if (T[r + extra] >= MOD) T[r + extra] -= MOD;
            if (extra < Emax)
                term = term * (M - extra) % MOD * inv[extra + 1] % MOD;
        }
    }
    for (int i = 1; i <= N; i++) printf("%lld\n", (long long)T[i]);
    return 0;
}
"""

MOD = 1111211113


def solve(n=10000):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "p908.c")
        exe = os.path.join(td, "p908")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O3", "-o", exe, src], check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    T = [0] + [int(x) for x in out.stdout.split()]
    # e[p] = number of sequences with minimal period exactly p;
    # T[p] = sum_{d|p} e[d].
    e = [0] * (n + 1)
    for p in range(1, n + 1):
        val = T[p]
        d = 1
        # subtract e[d] for proper divisors d of p
        divs = []
        i = 1
        while i * i <= p:
            if p % i == 0:
                divs.append(i)
                if i * i != p:
                    divs.append(p // i)
            i += 1
        for d in divs:
            if d < p:
                val -= e[d]
        e[p] = val % MOD
    return sum(e[1:]) % MOD


if __name__ == "__main__":
    print(solve())

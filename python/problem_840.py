"""Partition weights from the arithmetic derivative.

https://projecteuler.net/problem=840

With D the arithmetic derivative (and D(1) = 1 here), the generating
function is prod_{m>=1} 1/(1 - D(m) x^m).  Its logarithmic derivative gives
    s G(s) = sum_{i=1}^s c_i G(s-i),
    c_i = sum_{m | i} m D(m)^(i/m),
with G(0) = 1.  A C helper computes D up to 50000 from smallest prime
factors, builds c by iterating multiples, and evaluates the O(N^2)
convolution recurrence modulo the prime 999676999.

Answer: 194396971
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static const uint64_t MOD = 999676999ULL;
static uint64_t powmod(uint64_t a, uint64_t e) {
    uint64_t r = 1;
    while (e) { if (e & 1) r = r * a % MOD; a = a * a % MOD; e >>= 1; }
    return r;
}
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    int *spf = malloc((N + 1) * sizeof(int));
    for (int i = 0; i <= N; i++) spf[i] = i;
    for (int i = 2; (long long)i * i <= N; i++)
        if (spf[i] == i)
            for (int j = i * i; j <= N; j += i)
                if (spf[j] == j) spf[j] = i;
    long long *D = malloc((N + 1) * sizeof(long long));
    D[0] = 0; if (N >= 1) D[1] = 1;
    for (int m = 2; m <= N; m++) {
        int x = m; long long d = 0;
        while (x > 1) {
            int p = spf[x], e = 0;
            while (x % p == 0) { x /= p; e++; }
            d += (long long)m / p * e;
        }
        D[m] = d;
    }
    uint64_t *c = calloc(N + 1, sizeof(uint64_t));
    for (int m = 1; m <= N; m++) {
        uint64_t power = 1;
        for (int s = m; s <= N; s += m) {
            power = power * (D[m] % MOD) % MOD;
            c[s] = (c[s] + (uint64_t)m * power) % MOD;
        }
    }
    uint64_t *G = calloc(N + 1, sizeof(uint64_t));
    G[0] = 1;
    uint64_t total = 0;
    for (int s = 1; s <= N; s++) {
        unsigned __int128 acc = 0;
        for (int i = 1; i <= s; i++) {
            acc += (unsigned __int128)c[i] * G[s - i];
            if ((i & 1023) == 0) acc %= MOD;
        }
        G[s] = (uint64_t)(acc % MOD) * powmod(s, MOD - 2) % MOD;
        total += G[s];
        if (total >= (1ULL << 60)) total %= MOD;
    }
    printf("%llu %llu\n", (unsigned long long)G[N],
           (unsigned long long)(total % MOD));
    return 0;
}
"""


def g_and_s(n, exe):
    out = subprocess.run([exe, str(n)], capture_output=True, text=True,
                         check=True)
    g, s = out.stdout.split()
    return int(g), int(s)


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        assert g_and_s(10, exe) == (164, 396)
        ans = g_and_s(50000, exe)[1]
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

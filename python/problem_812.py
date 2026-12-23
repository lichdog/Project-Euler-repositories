"""Project Euler 812: counting dynamical polynomials by degree.
https://projecteuler.net/problem=812

Approach: roots are 2cos(2*pi*k/m), grouped into irreducible factors of
degree phi(m)/2 (degree 1 for m = 1, 2).  Multiplicities must be
nonincreasing along each dyadic chain over an odd base b, with one
exceptional chain through m = 1, 2, 4, ... where the critical root 0
allows e_4 <= 2 e_2.  For odd b >= 3 with a = phi(b)/2 the chain
contributes prod_j 1/(1 - x^(2^j a)); the exceptional chain contributes
1/2 + (1 + x) prod_{j>=1} 1/(1 - x^(2^j)) / (2 (1 - x) (1 - x^2)).
The coefficient of x^10000 is extracted modulo 998244353: the main
product via its log-derivative recurrence in an embedded C helper, the
exceptional series by elementary prefix sums.

Answer: 986262698
"""
import subprocess
import tempfile
import os

import numpy as np

MOD = 998244353
N = 10000

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
static const long long MOD = 998244353LL;
int main(void) {
    int N = 10000;
    long long *sigma = calloc(N + 1, sizeof(long long));
    /* sigma is read from stdin: N+1 values */
    for (int i = 0; i <= N; i++) { if (scanf("%lld", &sigma[i]) != 1) return 1; }
    long long *g = calloc(N + 1, sizeof(long long));
    long long *inv = malloc((N + 1) * sizeof(long long));
    g[0] = 1; inv[1] = 1;
    for (int i = 2; i <= N; i++) inv[i] = MOD - MOD / i * inv[MOD % i] % MOD;
    for (int n = 1; n <= N; n++) {
        __int128 acc = 0;
        for (int k = 1; k <= n; k++) {
            acc += (__int128)(sigma[k] % MOD) * g[n - k];
            if ((k & 1023) == 0) acc %= MOD;
        }
        g[n] = (long long)(acc % MOD) * inv[n] % MOD;
    }
    for (int i = 0; i <= N; i++) printf("%lld\n", g[i]);
    return 0;
}
"""


def solve():
    lim = 60000
    phi = np.arange(lim + 1, dtype=np.int64)
    for i in range(2, lim + 1):
        if phi[i] == i:
            phi[i::i] -= phi[i::i] // i
    mult = np.zeros(N + 1, dtype=np.int64)
    for b in range(3, lim + 1, 2):
        a = int(phi[b] // 2)
        w = a
        while w <= N:
            mult[w] += 1
            if w > N // 2:
                break
            w *= 2
    sigma = np.zeros(N + 1, dtype=np.int64)
    for d in range(1, N + 1):
        if mult[d]:
            sigma[d::d] += d * mult[d]
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        inp = "\n".join(str(int(x)) for x in sigma)
        out = subprocess.run(
            [exe], input=inp, check=True, capture_output=True, text=True
        ).stdout
    g = [int(x) for x in out.split()]
    # Exceptional chain series F1.
    p = [0] * (N + 1)
    p[0] = 1
    coin = 2
    while coin <= N:
        for i in range(coin, N + 1):
            p[i] = (p[i] + p[i - coin]) % MOD
        coin *= 2
    a = [(p[i] + (p[i - 1] if i else 0)) % MOD for i in range(N + 1)]
    b = [0] * (N + 1)
    for i in range(N + 1):
        b[i] = (a[i] + (b[i - 2] if i >= 2 else 0)) % MOD
    h = []
    s = 0
    for x in b:
        s = (s + x) % MOD
        h.append(s)
    inv2 = pow(2, -1, MOD)
    f1 = [(h[i] + (1 if i == 0 else 0)) * inv2 % MOD for i in range(N + 1)]
    ans = sum(f1[i] * g[N - i] for i in range(N + 1)) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

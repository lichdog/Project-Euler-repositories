"""Sum of black/white face imbalances over non-crossing chord cuttings.

https://projecteuler.net/problem=892

Approach: fix a boundary arc and colour its face black.  For a
disk with 2m boundary points let F_m(x) be the generating
function of configurations by x^(black-white faces).  Matching
the first point to point 2k splits the disk into a part with
2k-2 points whose distinguished face is white (contributing
F_{k-1}(x^-1)) and a part with 2(m-k) points whose distinguished
face is the same black face (contributing F_{m-k}(x)); hence
F_m = sum_k F_{m-k}(x) F_{k-1}(x^-1) for m >= 1, with F_0 = x.
For F(z,x) = sum_m F_m(x) z^m this gives, with G = F - x,
G = z (G+x)(G+x^-1) (using F(z,x)-x = F(z,x^-1)-x^-1).
Lagrange inversion then gives, for n >= 1,
    F_n(x) = (1/n) [u^(n-1)] ((u+x)(u+x^-1))^n,
so the number of cuttings of the 2n-gon with black-white
difference j = n-1-2a is C(n,a) C(n,a+1) / n.  Therefore
D(n) = sum_a |n-1-2a| C(n,a) C(n,a+1) / n.  The summand
telescopes: with T_a = n C(n-1,a) C(n-1,a+1) one has
T_a - T_{a-1} = (n-1-2a) C(n,a) C(n,a+1), so summing the
positive terms gives, with a_m = C(2m,m),
    D(2m)   = a_m^2 / 2,
    D(2m+1) = 2m a_m^2 / (m+1).
(Checks: D(3) = 4 and D(100) mod 1234567891 = 1172122931.)
Summing these for n <= 10^7 modulo the prime 1234567891 is a
single loop over m <= 5*10^6 updating a_m by
a_{m} = a_{m-1} * 2(2m-1)/m, done in a small embedded C
helper for speed (with a pure-Python fallback).

Answer: 469137427
"""
import math
import subprocess
import tempfile
import os

MOD = 1234567891

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const long long MOD = 1234567891LL;
    const long long M = 5000000LL;
    long long *inv = malloc((M + 2) * sizeof(long long));
    if (!inv) return 1;
    inv[1] = 1;
    for (long long i = 2; i <= M + 1; i++)
        inv[i] = MOD - (MOD / i) * inv[MOD % i] % MOD;
    long long a = 1, total = 0;
    for (long long m = 1; m <= M; m++) {
        a = a * (2 * (2 * m - 1) % MOD) % MOD * inv[m] % MOD;
        long long coeff = inv[2];
        if (m < M) coeff = (coeff + 2 * m % MOD * inv[m + 1]) % MOD;
        total = (total + coeff * a % MOD * a) % MOD;
    }
    printf("%lld\n", total);
    free(inv);
    return 0;
}
"""


def D(n):
    if n % 2 == 0:
        m = n // 2
        return math.comb(2 * m, m) ** 2 // 2
    m = n // 2
    return 2 * m * math.comb(2 * m, m) ** 2 // (m + 1)


def solve_python():
    M = 5_000_000
    inv = [0] * (M + 2)
    inv[1] = 1
    for i in range(2, M + 2):
        inv[i] = MOD - (MOD // i) * inv[MOD % i] % MOD
    a = 1
    total = 0
    for m in range(1, M + 1):
        a = a * 2 * (2 * m - 1) % MOD * inv[m] % MOD
        coeff = inv[2]
        if m < M:
            coeff = (coeff + 2 * m * inv[m + 1]) % MOD
        total = (total + coeff * a % MOD * a) % MOD
    return total


def solve():
    assert D(3) == 4
    assert D(100) % MOD == 1172122931
    try:
        with tempfile.TemporaryDirectory() as td:
            src = os.path.join(td, "helper.c")
            exe = os.path.join(td, "helper")
            with open(src, "w") as f:
                f.write(C_CODE)
            subprocess.run(["gcc", "-O2", "-o", exe, src], check=True,
                           capture_output=True, timeout=120)
            out = subprocess.run([exe], check=True, capture_output=True,
                                 text=True, timeout=300)
            return int(out.stdout.strip())
    except Exception:
        return solve_python()


if __name__ == "__main__":
    print(solve())

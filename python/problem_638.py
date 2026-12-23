"""Problem 638: Weighted lattice paths.
https://projecteuler.net/problem=638
Approach: Summing k^(area under path) over monotone paths gives the
Gaussian binomial coefficient [a+b choose a]_k, which equals
prod_{i=1}^a (1 - k^(b+i)) / (1 - k^i).  For a = b = 10^k + k this product
is evaluated directly modulo 10^9+7 by a compiled loop maintaining the two
geometric progressions of powers; the k = 1 term is an ordinary binomial
coefficient.
"""
import os
import subprocess
import tempfile
from math import comb

MOD = 1_000_000_007

C_CODE = r"""
#include <stdio.h>
static const long long MOD = 1000000007LL;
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
    long long total = 0;
    for (int k = 2; k <= 7; k++) {
        long long n = 1;
        for (int i = 0; i < k; i++) n *= 10;
        n += k;
        long long num = 1, den = 1;
        long long pow_i = k;                    /* k^i, i = 1 first */
        long long pow_ni = modpow(k, n + 1);    /* k^(n+i), i = 1 first */
        for (long long i = 1; i <= n; i++) {
            num = num * ((1 - pow_ni + MOD) % MOD) % MOD;
            den = den * ((1 - pow_i + MOD) % MOD) % MOD;
            pow_i = pow_i * k % MOD;
            pow_ni = pow_ni * k % MOD;
        }
        total = (total + num * modpow(den, MOD - 2)) % MOD;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def c_value(a, b, k):
    """C(a, b, k) modulo MOD by the Gaussian binomial product (small cases)."""
    if k == 1:
        return comb(a + b, a) % MOD
    num = den = 1
    for i in range(1, a + 1):
        num = num * (1 - pow(k, b + i, MOD)) % MOD
        den = den * (1 - pow(k, i, MOD)) % MOD
    return num * pow(den, MOD - 2, MOD) % MOD


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], capture_output=True, text=True, check=True)
    return (comb(22, 11) + int(out.stdout.strip())) % MOD


if __name__ == "__main__":
    print(solve())

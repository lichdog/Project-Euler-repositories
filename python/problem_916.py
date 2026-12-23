"""Problem 916: Permutations of 2n elements with longest increasing subsequence at most n+1 and longest decreasing subsequence at most two, for n=10^8.
Approach: By Robinson-Schensted, the shape has at most two rows and first row at most n+1, so only shapes (n,n) and (n+1,n-1) occur; the count is the sum of squares of their standard Young tableaux counts, Catalan's number and 3n/(n+2) times it. The central binomial coefficient modulo 1e9+7 is evaluated by an embedded C loop over 10^8 factors.
Answer: 877789135
Link: https://projecteuler.net/problem=916
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdint.h>
int main(void) {
    const int64_t MOD = 1000000007LL;
    const int64_t n = 100000000LL;
    int64_t num = 1, den = 1;
    for (int64_t i = 1; i <= n; i++) {
        num = num * ((n + i) % MOD) % MOD;
        den = den * (i % MOD) % MOD;
    }
    /* modular inverse of den by Fermat */
    int64_t inv = 1, base = den, exp = MOD - 2;
    while (exp) {
        if (exp & 1) inv = inv * base % MOD;
        base = base * base % MOD;
        exp >>= 1;
    }
    printf("%lld\n", (long long)(num * inv % MOD));
    return 0;
}
"""

MOD = 1_000_000_007


def _central_binomial_mod():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "binom.c")
        exe = os.path.join(td, "binom")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


def solve(n=10**8):
    if n == 10**8:
        binom = _central_binomial_mod()
    else:
        from math import comb
        binom = comb(2 * n, n) % MOD
    catalan = binom * pow(n + 1, -1, MOD) % MOD
    other = catalan * (3 * n % MOD) % MOD * pow(n + 2, -1, MOD) % MOD
    return (catalan * catalan + other * other) % MOD


if __name__ == "__main__":
    print(solve())

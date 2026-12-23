"""Problem 602: Coefficient c(10^7, 4*10^6) of the expected product of
friends' head counts, modulo 10^9+7.
https://projecteuler.net/problem=602
Approach: If t full rounds pass before Alice's first head, each friend's
count is binomial(t, 1-p), so e(n,p) = (1-p)^(n+1) * sum_t t^n p^t.
Only t <= k affects the coefficient of p^k, giving a finite alternating
binomial sum, evaluated by a compiled helper.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
static const long long MOD = 1000000007LL;
static long long modpow(long long a, long long e){
    long long r = 1;
    while(e){
        if(e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
int main(int argc, char **argv){
    long long n = atoll(argv[1]);
    long long k = atoll(argv[2]);
    long long *inv = malloc((k + 2) * sizeof(long long));
    inv[1] = 1;
    for(long long i = 2; i <= k + 1; i++)
        inv[i] = MOD - (MOD / i) * inv[MOD % i] % MOD;
    /* binom[j] = C(n+1, j) for j = 0..k, built by recurrence */
    long long *binom = malloc((k + 1) * sizeof(long long));
    binom[0] = 1;
    for(long long j = 1; j <= k; j++)
        binom[j] = binom[j-1] * ((n + 2 - j) % MOD) % MOD * inv[j] % MOD;
    long long total = 0;
    for(long long t = 0; t <= k; t++){
        long long term = modpow(t, n) * binom[k - t] % MOD;
        if((k - t) & 1) total -= term;
        else total += term;
        if(total >= (1LL << 62) || total <= -(1LL << 62)) total %= MOD;
    }
    total %= MOD;
    if(total < 0) total += MOD;
    printf("%lld\n", total);
    return 0;
}
"""


def coeff(n, k):
    """Coefficient of p^k in e(n, p), modulo 10^9+7."""
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "coeff.c")
        binary = os.path.join(tmp, "coeff")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(n), str(k)], text=True)
    return int(output)


def solve():
    return coeff(10_000_000, 4_000_000)


if __name__ == "__main__":
    print(solve())

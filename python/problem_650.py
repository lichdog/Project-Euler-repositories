"""Problem 650: Divisors of the binomial product, S(20000).
https://projecteuler.net/problem=650
Approach: The exponent of a prime p in B(n) = prod_k C(n, k) is
sum over prime powers q = p^j of floor(n/q) * (q - 1 - (n mod q)), from
Legendre's formula applied to (n!)^(n+1) / (prod_k k!)^2.  Then
D(n) = prod_p (p^(e_p+1) - 1)/(p - 1).  A compiled loop evaluates this
product for every n up to 20000 modulo 10^9+7 and accumulates S(n).
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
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
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    unsigned char *comp = calloc(N + 1, 1);
    int *primes = malloc(sizeof(int) * (N + 1));
    int pi = 0;
    for (int i = 2; i <= N; i++) {
        if (!comp[i]) {
            primes[pi++] = i;
            if (1LL * i * i <= N)
                for (int j = i * i; j <= N; j += i) comp[j] = 1;
        }
    }
    long long *inv_p_minus_1 = malloc(sizeof(long long) * pi);
    for (int i = 0; i < pi; i++)
        inv_p_minus_1[i] = modpow(primes[i] - 1, MOD - 2);
    long long total = 0;
    for (int n = 1; n <= N; n++) {
        long long d = 1;
        for (int i = 0; i < pi && primes[i] <= n; i++) {
            long long p = primes[i];
            long long e = 0;
            for (long long q = p; q <= n; ) {
                long long a = n / q;
                long long r = n % q;
                e += a * (q - 1 - r);
                if (q > n / p) break;
                q *= p;
            }
            if (e == 0) continue;
            long long factor = (modpow(p, e + 1) - 1 + MOD) % MOD;
            d = d * factor % MOD * inv_p_minus_1[i] % MOD;
        }
        total += d;
        if (total >= (1LL << 62)) total %= MOD;
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def s_value(n):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run(
            [exe, str(n)], capture_output=True, text=True, check=True
        )
    return int(out.stdout.strip())


def solve():
    return s_value(20000)


if __name__ == "__main__":
    print(solve())

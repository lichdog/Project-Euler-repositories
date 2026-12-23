"""Problem 590: Number of sets whose least common multiple is lcm(1..50000), modulo 10^9.
https://projecteuler.net/problem=590
Approach: Inclusion-exclusion over the primes whose exponent is not attained:
if the exponents in the lcm are e_i, the count is a signed sum of powers of
two, 2^D where D is a product of (e_i+1) or e_i factors. The 5085 primes with
exponent 1 are summed with binomial coefficients; the remaining categories
give about eleven thousand products. The sum is evaluated modulo 5^9 (where
the exponent of two reduces modulo phi(5^9)) and modulo 512, where every term
vanishes, then combined by CRT. A compiled helper runs the double sum.
"""
import math
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(void){
    int a, nitems;
    if(scanf("%d %d", &a, &nitems) != 2) return 1;
    long long *binom = malloc((a + 1) * sizeof(long long));
    for(int i = 0; i <= a; i++) if(scanf("%lld", &binom[i]) != 1) return 1;
    long long *P = malloc(nitems * sizeof(long long));
    long long *coeff = malloc(nitems * sizeof(long long));
    for(int i = 0; i < nitems; i++)
        if(scanf("%lld %lld", &P[i], &coeff[i]) != 2) return 1;
    const long long MOD = 1953125LL, PHI = 1562500LL;
    long long *pow2 = malloc(PHI * sizeof(long long));
    long long x = 1;
    for(long long i = 0; i < PHI; i++){ pow2[i] = x; x = x * 2 % MOD; }
    long long total = 0, pow2j = 1;
    for(int j = 0; j <= a; j++){
        long long inner = 0;
        for(int i = 0; i < nitems; i++)
            inner = (inner + coeff[i] * pow2[(pow2j * P[i]) % PHI]) % MOD;
        total = (total + binom[j] * inner) % MOD;
        pow2j = pow2j * 2 % PHI;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def exponent_categories(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    categories = {}
    for p in range(2, n + 1):
        if sieve[p]:
            e, q = 1, p
            while q * p <= n:
                e += 1
                q *= p
            categories[e] = categories.get(e, 0) + 1
    return categories


def solve(n=50000):
    categories = exponent_categories(n)
    a = categories.pop(1, 0)
    items = [(1, 1)]
    for e, count in categories.items():
        new = []
        for s in range(count + 1):
            factor = (e + 1) ** (count - s) * e**s
            coeff = math.comb(count, s) * (-1) ** s
            for product, c in items:
                new.append((product * factor, c * coeff))
        items = new

    mod5 = 5**9
    phi = 4 * 5**8
    # Signed binomial coefficients C(a, j) * (-1)^(a-j) modulo 5^9, tracked
    # through their 5-adic valuation and unit part.
    binom = []
    unit, v5 = 1, 0

    def strip5(x):
        e = 0
        while x % 5 == 0:
            x //= 5
            e += 1
        return x, e

    for j in range(a + 1):
        if j:
            num, e1 = strip5(a - j + 1)
            den, e2 = strip5(j)
            unit = unit * num % mod5 * pow(den, -1, mod5) % mod5
            v5 += e1 - e2
        value = 0 if v5 >= 9 else unit * pow(5, v5, mod5) % mod5
        if (a - j) % 2:
            value = (-value) % mod5
        binom.append(value)

    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "lcm.c")
        binary = os.path.join(tmp, "lcm")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-march=native", "-o", binary, source], check=True)
        payload = (
            f"{a} {len(items)}\n"
            + " ".join(map(str, binom))
            + "\n"
            + "\n".join(f"{p % phi} {c % mod5}" for p, c in items)
        )
        output = subprocess.check_output([binary], input=payload, text=True)
    total5 = int(output)
    # Every term is divisible by 512, so combine 0 mod 512 with total5 mod 5^9.
    return 512 * ((total5 * pow(512, -1, mod5)) % mod5)


if __name__ == "__main__":
    print(solve())

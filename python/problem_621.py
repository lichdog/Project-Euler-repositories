"""Problem 621: Number of ways to write 17526*10^9 as a sum of three
triangular numbers, order mattering.
https://projecteuler.net/problem=621
Approach: With triangular numbers a(a+1)/2, the count G(N) satisfies
8*G(N) = r_3(8N+3), the number of representations of 8N+3 as a sum of
three squares, since every such representation has all entries odd.
Gauss's formula r_3(M) = 6*H(4M) in terms of the Hurwitz class number
reduces, writing M = s^2*m with m squarefree, to the class number h(-m)
times an explicit factor summed over divisors of 2s involving Kronecker
symbols. The class number is counted from reduced primitive binary
quadratic forms of discriminant -m, factoring (m+b^2)/4 for all odd b by a
segmented sieve in a compiled helper.
"""
import math
import os
import random
import subprocess
import tempfile
from fractions import Fraction

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static long long modpow(long long a, long long e, long long mod){
    long long r = 1 % mod;
    a %= mod;
    while(e){
        if(e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return r;
}
static long long tonelli(long long n, long long p){
    if(n == 0) return 0;
    if(p == 2) return n;
    if(modpow(n, (p - 1) / 2, p) != 1) return -1;
    if(p % 4 == 3) return modpow(n, (p + 1) / 4, p);
    long long q = p - 1;
    int s = 0;
    while((q & 1) == 0){ q >>= 1; s++; }
    long long z = 2;
    while(modpow(z, (p - 1) / 2, p) != p - 1) z++;
    long long c = modpow(z, q, p);
    long long x = modpow(n, (q + 1) / 2, p);
    long long t = modpow(n, q, p);
    int m = s;
    while(t != 1){
        long long t2 = t * t % p;
        int i = 1;
        while(i < m && t2 != 1){ t2 = t2 * t2 % p; i++; }
        long long b = modpow(c, 1LL << (m - i - 1), p);
        x = x * b % p;
        c = b * b % p;
        t = t * c % p;
        m = i;
    }
    return x;
}
static long long llgcd(long long a, long long b){
    while(b){ long long t = a % b; a = b; b = t; }
    return a;
}
int main(int argc, char **argv){
    long long m = atoll(argv[1]);
    long long bmax = sqrtl((long double)m / 3.0L);
    while(3 * (bmax + 1) * (bmax + 1) <= m) bmax++;
    while(3 * bmax * bmax > m) bmax--;
    int nb = (int)((bmax + 1) / 2);
    unsigned long long *val = malloc(nb * sizeof(unsigned long long));
    unsigned long long *rem = malloc(nb * sizeof(unsigned long long));
    for(int i = 0; i < nb; i++){
        long long b = 2LL * i + 1;
        val[i] = (unsigned long long)((m + b * b) / 4);
        rem[i] = val[i];
    }
    /* factorisation of each val[i], found by segmented sieving */
    static long long fac_p[200000][16];
    static int fac_e[200000][16];
    static unsigned char nfac[200000];
    long long vmax = (m + bmax * bmax) / 4;
    long long pmax = sqrtl((long double)vmax);
    while((pmax + 1) * (pmax + 1) <= vmax) pmax++;
    char *comp = calloc(pmax + 1, 1);
    for(long long p = 3; p <= pmax; p += 2){
        if(comp[p]) continue;
        if(p * p <= pmax)
            for(long long j = p * p; j <= pmax; j += 2 * p) comp[j] = 1;
        long long a_mod = (p - (m % p)) % p;
        long long root = tonelli(a_mod, p);
        if(root < 0) continue;
        long long roots[2] = {root, (p - root) % p};
        for(int ri = 0; ri < 2; ri++){
            long long r = roots[ri];
            if(ri == 1 && r == roots[0]) continue;
            long long b = r;
            if(b == 0) b = p;
            if((b & 1) == 0) b += p;
            for(; b <= bmax; b += 2 * p){
                int idx = (int)((b - 1) / 2);
                int e = 0;
                while(rem[idx] % (unsigned long long)p == 0){
                    rem[idx] /= (unsigned long long)p;
                    e++;
                }
                if(e){
                    fac_p[idx][nfac[idx]] = (int)p;
                    fac_e[idx][nfac[idx]] = e;
                    nfac[idx]++;
                }
            }
        }
    }
    long long count = 0;
    for(int i = 0; i < nb; i++){
        long long b = 2LL * i + 1;
        if(rem[i] > 1){
            fac_p[i][nfac[i]] = (int)rem[i];
            fac_e[i][nfac[i]] = 1;
            nfac[i]++;
        }
        unsigned long long divisors[4096];
        int ndiv = 1;
        divisors[0] = 1;
        for(int f = 0; f < nfac[i]; f++){
            int cur = ndiv;
            unsigned long long mult = 1;
            for(int e = 1; e <= fac_e[i][f]; e++){
                mult *= (unsigned long long)fac_p[i][f];
                for(int j = 0; j < cur; j++)
                    divisors[ndiv++] = divisors[j] * mult;
            }
        }
        for(int j = 0; j < ndiv; j++){
            unsigned long long a = divisors[j];
            if(a < (unsigned long long)b) continue;
            if(a * a > val[i]) continue;
            unsigned long long c = val[i] / a;
            if(llgcd(llgcd((long long)a, b), (long long)c) != 1) continue;
            count += (a == (unsigned long long)b || a == c) ? 1 : 2;
        }
    }
    printf("%lld\n", count);
    return 0;
}
"""


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _factor(n, rng, out):
    if n == 1:
        return
    if _is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    while True:
        x = rng.randrange(n)
        c = rng.randrange(1, n)
        y, d = x, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            break
    _factor(d, rng, out)
    _factor(n // d, rng, out)


def _class_number(m):
    """Class number of primitive forms of discriminant -m (m = 3 mod 4)."""
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "classnum.c")
        binary = os.path.join(tmp, "classnum")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary, str(m)], text=True)
    return int(output)


def _kronecker(d, p):
    if p == 2:
        return 1 if d % 8 in (1, 7) else -1
    if d % p == 0:
        return 0
    return 1 if pow(d, (p - 1) // 2, p) == 1 else -1


def triangular_ways(n):
    total = 8 * n + 3
    factors = {}
    _factor(total, random.Random(12345), factors)
    s, m = 1, 1
    for p, e in factors.items():
        s *= p ** (e // 2)
        if e % 2:
            m *= p
    h = _class_number(m)
    h_weighted = Fraction(h, 3) if m == 3 else Fraction(h)
    # Sum over f dividing 2s of f * prod_{p|f} (1 - (D0/p)/p), D0 = -m.
    two_s_factors = {}
    for p, e in factors.items():
        if e // 2:
            two_s_factors[p] = e // 2
    two_s_factors[2] = two_s_factors.get(2, 0) + 1
    divisors = [1]
    for p, e in two_s_factors.items():
        divisors = [d * p**i for d in divisors for i in range(e + 1)]
    factor_sum = Fraction(0)
    for f in divisors:
        term = Fraction(f)
        for p in two_s_factors:
            if f % p == 0:
                term *= 1 - Fraction(_kronecker(-m, p), p)
        factor_sum += term
    result = Fraction(3, 4) * h_weighted * factor_sum
    assert result.denominator == 1
    return int(result)


def solve():
    return triangular_ways(17526 * 10**9)


if __name__ == "__main__":
    print(solve())

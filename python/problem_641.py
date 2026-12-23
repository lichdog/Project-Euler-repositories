"""Problem 641: A long row of dice, f(10^36).
https://projecteuler.net/problem=641
Approach: Die i is turned tau(i)-1 times, so it shows 1 iff tau(i) is
1 mod 6, i.e. i = m^2 with tau(m^2) = 1 mod 3.  That means no prime
exponent of m is 1 mod 3 and an even number of exponents are 2 mod 3.
Writing m = x^3 y^2 with y squarefree of even omega (equivalently
mu(y) = 1) and swapping the order of summation reduces the count to
sum_{t>=1} W(floor((10^6/t)^(3/2))), where W(N) counts y <= N with
mu(y) = 1.  A compiled helper sieves mu, uses W = (Q + M)/2 with Q the
squarefree count and M the Mertens function (Du Jiao sieve) for the
99 large arguments, and a prefix table for the rest.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static const int LIM = 5000000;
static signed char *mu;
static int *mertens_pref;
static long long *memo_keys;
static long long *memo_vals;
static int memo_cap, memo_n;
static unsigned long long hash64(unsigned long long x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL;
    x ^= x >> 33; return x;
}
static long long mertens(long long x) {
    if (x <= LIM) return mertens_pref[x];
    unsigned long long h = hash64((unsigned long long)x) & (memo_cap - 1);
    while (memo_keys[h] != 0 && memo_keys[h] != x) h = (h + 1) & (memo_cap - 1);
    if (memo_keys[h] == x) return memo_vals[h];
    long long ans = 1;
    for (long long l = 2; l <= x; ) {
        long long q = x / l;
        long long r = x / q;
        ans -= (r - l + 1) * mertens(q);
        l = r + 1;
    }
    /* insert (table is sized generously; no rehash needed) */
    h = hash64((unsigned long long)x) & (memo_cap - 1);
    while (memo_keys[h] != 0 && memo_keys[h] != x) h = (h + 1) & (memo_cap - 1);
    memo_keys[h] = x;
    memo_vals[h] = ans;
    memo_n++;
    return ans;
}
static long long squarefree_count(long long x) {
    long long ans = 0;
    for (long long d = 1; d * d <= x; d++) {
        if (mu[d]) ans += (long long)mu[d] * (x / (d * d));
    }
    return ans;
}
static long long W_large(long long x) {
    return (squarefree_count(x) + mertens(x)) / 2;
}
int main(void) {
    /* Linear sieve for mu up to LIM. */
    mu = malloc(LIM + 1);
    int *primes = malloc(sizeof(int) * 400000);
    unsigned char *comp = calloc(LIM + 1, 1);
    int pi = 0;
    mu[1] = 1;
    for (int i = 2; i <= LIM; i++) {
        if (!comp[i]) { primes[pi++] = i; mu[i] = -1; }
        for (int j = 0; j < pi; j++) {
            long long v = 1LL * i * primes[j];
            if (v > LIM) break;
            comp[v] = 1;
            if (i % primes[j] == 0) { mu[v] = 0; break; }
            mu[v] = -mu[i];
        }
    }
    mertens_pref = malloc(sizeof(int) * (LIM + 1));
    mertens_pref[0] = 0;
    for (int i = 1; i <= LIM; i++) mertens_pref[i] = mertens_pref[i - 1] + mu[i];
    /* W prefix up to 10^6: count of mu(y) = 1. */
    int *wpref = malloc(sizeof(int) * 1000001);
    wpref[0] = 0;
    for (int i = 1; i <= 1000000; i++) wpref[i] = wpref[i - 1] + (mu[i] == 1);
    memo_cap = 1 << 20;
    memo_keys = calloc(memo_cap, sizeof(long long));
    memo_vals = malloc(sizeof(long long) * memo_cap);
    const long long A = 1000000LL;
    __int128 A3 = (__int128)A * A * A;
    long long total = 0;
    for (long long t = 1; t <= A; t++) {
        /* Y = floor((A/t)^(3/2)), adjusted exactly. */
        long double approx = powl((long double)A / (long double)t, 1.5L);
        long long y = (long long)approx;
        __int128 t3 = (__int128)t * t * t;
        while ((__int128)(y + 1) * (y + 1) * t3 <= A3) y++;
        while ((__int128)y * y * t3 > A3) y--;
        if (y == 0) break;
        if (y <= 1000000) total += wpref[y];
        else total += W_large(y);
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run([exe], capture_output=True, text=True, check=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

"""Problem 937: Sum of factorials lying in one part of an equiproduct partition of Z[sqrt(-2)].
Approach: Writing s(z)=+1 on A and -1 on B, the pair condition gives, for the prime-factor
exponent vector e of z, s(e)=(-1)^(number of odd coordinates) s(floor(e/2)); hence
s(z)=(-1)^(sum of binary popcounts of the exponents).  For n! only the prime 2 and inert
primes p=5,7 mod 8 contribute to the parity.  An embedded C helper factors successive
integers segmentally, maintains those exponents and the factorial modulo 1e9+7.
Answer: 792169346
Link: https://projecteuler.net/problem=937
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const long long MOD = 1000000007LL;

/* exponent storage for inert primes, split by size */
static uint32_t *v_small;   /* p <= 100000 */
static uint16_t *v_mid;     /* p <= 1000000 */
static uint8_t *v_large;    /* p > 1000000, indexed by p itself */
static long long Nglob;
static int get_v(long long p) {
    if (p <= 100000) return v_small[p];
    if (p <= 1000000) return v_mid[p];
    return v_large[p];
}
static void set_v(long long p, int v) {
    if (p <= 100000) v_small[p] = v;
    else if (p <= 1000000) v_mid[p] = v;
    else v_large[p] = (uint8_t)v;
}

int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    Nglob = N;
    v_small = calloc(100001, sizeof(uint32_t));
    v_mid = calloc(1000001, sizeof(uint16_t));
    v_large = calloc((size_t)N + 1, sizeof(uint8_t));
    /* primes up to 100000 by sieve (we need up to sqrt(N)=10000 for factoring,
       but the list is also used only there) */
    int LIM = 100000;
    char *is_composite = calloc(LIM + 1, 1);
    int primes[10000]; int nprimes = 0;
    for (int i = 2; i <= LIM; i++) if (!is_composite[i]) {
        if (i <= 10000) primes[nprimes++] = i;
        if ((long long)i * i <= LIM)
            for (long long j = 1LL * i * i; j <= LIM; j += i) is_composite[j] = 1;
    }
    const long long B = 1 << 20;
    uint32_t *rem = malloc(B * sizeof(uint32_t));
    unsigned char *flip = malloc(B);
    long long fact = 1;
    int parity = 0;
    long long v2 = 0;
    long long total = 0;
    for (long long L = 1; L <= N; L += B) {
        long long R = L + B - 1; if (R > N) R = N;
        long long sz = R - L + 1;
        for (long long i = 0; i < sz; i++) { rem[i] = (uint32_t)(L + i); flip[i] = 0; }
        if (L == 1) rem[0] = 1;
        for (int pi = 0; pi < nprimes; pi++) {
            long long p = primes[pi];
            if (p * p > R && p > 10000) break;
            long long start = (L + p - 1) / p * p;
            if (start < p * p && start == p) start += p; /* keep prime itself for rem handling below */
            /* We must divide out p from every multiple, including p itself,
               so start from the first multiple >= L, but skip n=p handled
               by the same loop (exponent 1).  Recompute start properly: */
            start = (L + p - 1) / p * p;
            int inert = (p % 8 == 5 || p % 8 == 7);
            for (long long m = start; m <= R; m += p) {
                long long i = m - L;
                if (rem[i] % p != 0) continue;
                int a = 0;
                while (rem[i] % p == 0) { rem[i] /= (uint32_t)p; a++; }
                if (p == 2) {
                    int change = __builtin_popcountll(v2 + a) - __builtin_popcountll(v2);
                    if (change & 1) flip[i] ^= 1;
                    v2 += a;
                } else if (inert) {
                    int v = get_v(p);
                    int change = __builtin_popcount(v + a) - __builtin_popcount(v);
                    if (change & 1) flip[i] ^= 1;
                    set_v(p, v + a);
                }
            }
        }
        for (long long i = 0; i < sz; i++) {
            long long n = L + i;
            if (n > 1) fact = fact * (n % MOD) % MOD;
            parity ^= flip[i];
            long long r = rem[i];
            if (r > 1 && (r % 8 == 5 || r % 8 == 7)) {
                /* r is prime (any composite remainder would have a factor
                   <= sqrt(N), already divided out), exponent 1 */
                int v = get_v(r);
                int change = __builtin_popcount(v + 1) - __builtin_popcount(v);
                if (change & 1) parity ^= 1;
                set_v(r, v + 1);
            }
            if (parity == 0) {
                total += fact;
                if (total >= (1LL << 62)) total %= MOD;
            }
        }
        total %= MOD;
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, "100000000"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

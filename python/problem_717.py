"""Sum over odd primes of a doubly exponential modular expression.

https://projecteuler.net/problem=717

For an odd prime p let A = 2^(2^p), q = floor(A/p) and r = A mod p.
We need g(p) = (q mod 2^p) mod p.  Put X = q mod 2^p; then
pX + r is a multiple of 2^p, say pX + r = m * 2^p with 1 <= m < p,
and reducing modulo p gives m = r * (2^p)^(-1) mod p, where
r = 2^(2^p) mod p is evaluated by reducing the exponent modulo p-1.
Then X = (m * 2^p - r)/p, and X mod p is obtained from the numerator
modulo p^2, which only needs 2^p mod p^2.  A C helper sieves the
primes below 10^7 and evaluates each term with Montgomery
multiplication modulo p^2.

Answer: 1603036763131
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t powmod_small(uint64_t a, uint64_t e, uint64_t mod) {
    uint64_t r = 1 % mod;
    a %= mod;
    while (e) {
        if (e & 1) r = (unsigned __int128)r * a % mod;
        a = (unsigned __int128)a * a % mod;
        e >>= 1;
    }
    return r;
}

/* Montgomery multiplication modulo odd mod < 2^63. */
static inline uint64_t mont_mul(uint64_t a, uint64_t b, uint64_t mod,
                                uint64_t inv) {
    unsigned __int128 t = (unsigned __int128)a * b;
    uint64_t m = (uint64_t)t * inv;
    unsigned __int128 u = (t + (unsigned __int128)m * mod) >> 64;
    uint64_t r = (uint64_t)u;
    if (r >= mod) r -= mod;
    return r;
}

static uint64_t powmod_mont(uint64_t a, uint64_t e, uint64_t mod) {
    uint64_t inv_mod = 1;
    for (int i = 0; i < 6; i++) inv_mod *= 2 - mod * inv_mod;
    uint64_t inv = -inv_mod;
    uint64_t r_mod = (uint64_t)(((unsigned __int128)1 << 64) % mod);
    uint64_t r2_mod = (uint64_t)((unsigned __int128)r_mod * r_mod % mod);
    uint64_t base = mont_mul(a % mod, r2_mod, mod, inv);
    uint64_t result = mont_mul(1, r2_mod, mod, inv);
    while (e) {
        if (e & 1) result = mont_mul(result, base, mod, inv);
        base = mont_mul(base, base, mod, inv);
        e >>= 1;
    }
    return mont_mul(result, 1, mod, inv);
}

static uint64_t g_of_prime(uint64_t p) {
    /* r = 2^(2^p) mod p, exponent reduced modulo p-1. */
    uint64_t e_red = powmod_small(2, p, p - 1);
    uint64_t r = powmod_small(2, e_red, p);
    /* m = r * (2^p)^(-1) mod p, in 1..p-1. */
    uint64_t two_p_mod_p = powmod_small(2, p, p);
    uint64_t m = r * powmod_small(two_p_mod_p, p - 2, p) % p;
    uint64_t mod = p * p;
    uint64_t two_p_mod_p2 = powmod_mont(2, p, mod);
    uint64_t numerator = (uint64_t)(((unsigned __int128)m * two_p_mod_p2
                                     + mod - r) % mod);
    return numerator / p;
}

int main(void) {
    const int N = 10000000;
    const int targets[3] = {100, 10000, 10000000};
    int ti = 0;
    char *composite = calloc(N / 2, 1);
    for (int i = 3; (long long)i * i < N; i += 2) {
        if (!composite[i / 2]) {
            for (int j = i * i; j < N; j += 2 * i) composite[j / 2] = 1;
        }
    }
    unsigned long long sum = 0;
    for (int p = 3; p < N; p += 2) {
        while (ti < 3 && p >= targets[ti]) {
            printf("%llu\n", sum);
            ti++;
        }
        if (!composite[p / 2]) sum += g_of_prime(p);
    }
    while (ti < 3) {
        printf("%llu\n", sum);
        ti++;
    }
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], capture_output=True, text=True, check=True)
    values = [int(x) for x in out.stdout.split()]
    assert values[0] == 474
    assert values[1] == 2819236
    return values[2]


if __name__ == "__main__":
    print(solve())

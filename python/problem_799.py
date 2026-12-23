"""Pentagonal number with over 100 representations as a sum of two.

https://projecteuler.net/problem=799

Approach: with x = 6N-1, u = 6a-1, v = 6b-1, the equation
P_N = P_a + P_b becomes u^2 + v^2 = x^2 + 1 with u, v = 5 (mod 6).
The number of representations of x^2+1 as a sum of two squares is governed
by P(x) = prod (e_p+1) over prime factors p = 1 (mod 4) of x^2+1: there
are about P(x)/2 unordered positive representations, so over 100 ways
needs P(x) >= 201.  A segmented sieve (embedded C helper) over
x = 5 (mod 6) up to 1.7*10^8 factors x^2+1 by primes up to 10^6 using
the roots of -1 modulo p, completes P(x) from the remaining cofactor
(which has at most two prime factors), and lists candidates with
P(x) >= 201 in increasing order.  For each candidate, Gaussian-integer
divisors of x^2+1 are enumerated from its prime factorisation and the
representations with u, v = 5 (mod 6) are counted; the first candidate
with over 100 ways gives the answer.

Answer: 1096910149053902
"""

import math
import os
import random
import subprocess
import tempfile

import numpy as np

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
static long long modpow_ll(long long a, long long e, long long mod) {
    long long r = 1;
    while (e) { if (e & 1) r = r * a % mod; a = a * a % mod; e >>= 1; }
    return r;
}
static uint64_t mulmod(uint64_t a, uint64_t b, uint64_t mod) {
    return (unsigned __int128)a * b % mod;
}
static uint64_t powmod_u(uint64_t a, uint64_t e, uint64_t mod) {
    uint64_t r = 1;
    while (e) { if (e & 1) r = mulmod(r, a, mod); a = mulmod(a, a, mod); e >>= 1; }
    return r;
}
static int is_prime_u(uint64_t n) {
    if (n < 2) return 0;
    for (uint64_t p = 2; p < 40; p++) if (n % p == 0) return n == p;
    uint64_t d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    uint64_t bases[] = {2ULL, 325ULL, 9375ULL, 28178ULL, 450775ULL,
                        9780504ULL, 1795265022ULL};
    for (int i = 0; i < 7; i++) {
        uint64_t a = bases[i] % n;
        if (a == 0) continue;
        uint64_t x = powmod_u(a, d, n);
        if (x == 1 || x == n - 1) continue;
        int comp = 1;
        for (int r = 1; r < s; r++) {
            x = mulmod(x, x, n);
            if (x == n - 1) { comp = 0; break; }
        }
        if (comp) return 0;
    }
    return 1;
}
int main(int argc, char **argv) {
    long long X = atoll(argv[1]);
    int Pmax = 1000000;
    char *comp = calloc(Pmax + 1, 1);
    int *primes = malloc((Pmax + 1) * sizeof(int));
    int *roots = malloc((Pmax + 1) * sizeof(int));
    int np = 0;
    for (int i = 2; i <= Pmax; i++) if (!comp[i]) {
        primes[np] = i;
        if (i == 2 || i % 4 == 1) {
            int r = 0;
            for (int a = 2; a < i; a++) {
                long long cand = modpow_ll(a, (i - 1) / 4, i);
                if (cand * cand % i == i - 1) { r = (int)cand; break; }
            }
            roots[np] = r;
        } else roots[np] = -1;
        np++;
        if ((long long)i * i <= Pmax)
            for (int j = i * i; j <= Pmax; j += i) comp[j] = 1;
    }
    int SEG = 5000000;
    uint64_t *rem = malloc(SEG * sizeof(uint64_t));
    int *prod = malloc(SEG * sizeof(int));
    for (long long L = 1; L <= X; L += SEG) {
        int sz = (X - L + 1 < SEG ? (int)(X - L + 1) : SEG);
        for (int i = 0; i < sz; i++) {
            long long x = L + i;
            rem[i] = (uint64_t)x * x + 1;
            prod[i] = 1;
        }
        for (int pi = 0; pi < np; pi++) {
            int p = primes[pi];
            if (p == 2) {
                for (int i = 0; i < sz; i++)
                    if ((L + i) & 1) rem[i] /= 2;
                continue;
            }
            if (p % 4 != 1) continue;
            int r = roots[pi];
            for (int s = 0; s < 2; s++) {
                long long root = s ? p - r : r;
                long long first = L + ((root - L) % p + p) % p;
                for (long long x = first; x < L + sz; x += p) {
                    int i = (int)(x - L), e = 0;
                    while (rem[i] % p == 0) { rem[i] /= p; e++; }
                    if (e) prod[i] *= (e + 1);
                }
            }
        }
        for (int i = 0; i < sz; i++) {
            long long x = L + i;
            if (x % 6 != 5 || prod[i] < 50) continue;
            uint64_t rm = rem[i];
            int contrib = 1;
            if (rm > 1) {
                uint64_t sq = sqrtl((long double)rm);
                while ((sq + 1) * (sq + 1) <= rm) sq++;
                while (sq * sq > rm) sq--;
                if (sq * sq == rm) contrib = 3;
                else if (is_prime_u(rm)) contrib = 2;
                else contrib = 4;
            }
            if (prod[i] * contrib >= 201)
                printf("%lld\n", x);
        }
        fflush(stdout);
    }
    return 0;
}
"""


def _primes_1mod4(limit: int = 1_000_000) -> np.ndarray:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = b"\x00" * ((limit - i * i) // i + 1)
    return np.array(
        [i for i in range(2, limit + 1) if sieve[i] and (i == 2 or i % 4 == 1)],
        dtype=np.int64,
    )


_PRIMES = _primes_1mod4()


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard(n: int) -> int:
    if n % 2 == 0:
        return 2
    while True:
        x = random.randrange(2, n)
        y, c, d = x, random.randrange(1, n), 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def _factorize(x: int) -> dict:
    m = x * x + 1
    fac = {}
    rem = m
    for i in np.nonzero(m % _PRIMES == 0)[0]:
        p = int(_PRIMES[i])
        e = 0
        while rem % p == 0:
            rem //= p
            e += 1
        if e:
            fac[p] = e
    if rem > 1:
        sq = math.isqrt(rem)
        if sq * sq == rem:
            fac[sq] = fac.get(sq, 0) + 2
        elif _is_prime(rem):
            fac[rem] = fac.get(rem, 0) + 1
        else:
            d = _pollard(rem)
            fac[d] = fac.get(d, 0) + 1
            fac[rem // d] = fac.get(rem // d, 0) + 1
    return fac


def count_ways(x: int) -> int:
    """Representations of P_{(x+1)/6} as a sum of two pentagonal numbers."""
    fac = _factorize(x)
    divisors = [(1, 1)] if fac.get(2, 0) == 1 else [(1, 0)]
    for p, e in fac.items():
        if p == 2:
            continue
        # p = a^2 + b^2
        a = math.isqrt(p)
        while True:
            bb2 = p - a * a
            b = math.isqrt(bb2)
            if b * b == bb2:
                break
            a -= 1
        pi_powers = [(1, 0)]
        conj_powers = [(1, 0)]
        for _ in range(e):
            u, v = pi_powers[-1]
            pi_powers.append((u * a - v * b, u * b + v * a))
            u, v = conj_powers[-1]
            conj_powers.append((u * a + v * b, -u * b + v * a))
        new = []
        for u, v in divisors:
            for aexp in range(e + 1):
                p1 = pi_powers[aexp]
                p2 = conj_powers[e - aexp]
                w = (p1[0] * p2[0] - p1[1] * p2[1],
                     p1[0] * p2[1] + p1[1] * p2[0])
                new.append((u * w[0] - v * w[1], u * w[1] + v * w[0]))
        divisors = new
    reps = set()
    for u, v in divisors:
        a, b = sorted((abs(u), abs(v)))
        if a > 0:
            reps.add((a, b))
    return sum(1 for a, b in reps if a % 6 == 5 and b % 6 == 5)


def candidates(bound: int = 170_000_000) -> list[int]:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sieve.c")
        exe = os.path.join(td, "sieve")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run(
            [exe, str(bound)], capture_output=True, text=True, check=True
        )
        return [int(line) for line in out.stdout.split()]


def solve() -> int:
    for x in candidates():
        if count_ways(x) > 100:
            n = (x + 1) // 6
            ans = n * (3 * n - 1) // 2
            print(ans)
            return ans
    raise RuntimeError("no candidate found within bound")


if __name__ == "__main__":
    solve()

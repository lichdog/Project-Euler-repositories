"""Problem 971: Sum over primes p = 1 mod 5 up to 10^8 of the number of periodic points of x -> x^k + x mod p, where p = 5k - 4.
Approach: Since k - 1 = (p - 1)/5, for x != 0 the map is x -> x(1 + omega) where omega = x^((p-1)/5) is a fifth root of unity determined by the class of x in F_p^* / (F_p^*)^5. The class evolves by j -> j + ind(1 + zeta^j) on Z/5, and exactly the classes on cycles of this 5-node map consist of periodic points, giving C(p) = 1 + t(p-1)/5 with t the number of cyclic classes. Only two discrete-log indices need computing per prime (the others follow from 1 + zeta^4 = zeta^4(1 + zeta) and 1 + zeta^3 = zeta^3(1 + zeta^2), noting ind(zeta^m) = m(p-1)/5 mod 5); an embedded C helper sieves and evaluates them.
Answer: 33626723890930
Link: https://projecteuler.net/problem=971
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long powmod(long long a, long long e, long long mod) {
    long long r = 1;
    a %= mod;
    while (e) {
        if (e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return r;
}

int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    /* Odd-only sieve: index i represents 2i+1. */
    long long half = (N + 1) / 2;
    unsigned char *composite = calloc(half, 1);
    for (long long i = 3; i * i <= N; i += 2) {
        if (!composite[i / 2]) {
            for (long long j = i * i; j <= N; j += 2 * i)
                composite[j / 2] = 1;
        }
    }
    long long total = 0;
    for (long long p = 11; p <= N; p += 10) {
        if (composite[p / 2]) continue;
        long long e = (p - 1) / 5;
        long long zeta = 1;
        int d0;
        for (long long a = 2;; a++) {
            zeta = powmod(a, e, p);
            if (zeta != 1) {
                d0 = (a == 2) ? 1 : 0;
                break;
            }
        }
        long long zp[5];
        zp[0] = 1;
        for (int i = 1; i < 5; i++) zp[i] = zp[i - 1] * zeta % p;
        int d[5];
        d[0] = d0;
        for (int j = 1; j <= 2; j++) {
            long long w = powmod(1 + zp[j], e, p);
            d[j] = 0;
            for (int t = 0; t < 5; t++)
                if (zp[t] == w) d[j] = t;
        }
        d[3] = (3 * (int)(e % 5) + d[2]) % 5;
        d[4] = (4 * (int)(e % 5) + d[1]) % 5;
        int nxt[5], indeg[5] = {0, 0, 0, 0, 0};
        for (int j = 0; j < 5; j++) {
            nxt[j] = (j + d[j]) % 5;
            indeg[nxt[j]]++;
        }
        /* Eliminate non-cyclic nodes. */
        int queue[5], qh = 0, qt = 0, removed = 0;
        for (int j = 0; j < 5; j++) if (indeg[j] == 0) queue[qt++] = j;
        while (qh < qt) {
            int j = queue[qh++];
            removed++;
            if (--indeg[nxt[j]] == 0) queue[qt++] = nxt[j];
        }
        long long t = 5 - removed;
        total += 1 + t * (p - 1) / 5;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def sum_c(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, str(n)], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


def solve():
    return sum_c(10**8)


if __name__ == "__main__":
    print(solve())

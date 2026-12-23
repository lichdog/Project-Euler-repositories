"""
Project Euler 753: Fermat Equation
https://projecteuler.net/problem=753

Sum over primes p < 6,000,000 of the number of solutions of
a^3 + b^3 = c^3 modulo p with 1 <= a, b, c < p.

Approach: if p is congruent to 2 modulo 3, cubing is a bijection on
the non-zero residues, so a solution exists exactly when a != -b,
giving F(p) = (p-1)(p-2).  If p is congruent to 1 modulo 3, the
projective curve X^3 + Y^3 = Z^3 is an elliptic curve with
p + 1 - L points over F_p, where 4p = L^2 + 27M^2 and L is
congruent to 2 modulo 3 (the sign is forced, since 3 does not
divide L).  The affine cone therefore has p^2 - L(p-1) points;
removing the zero solution and the 9(p-1) solutions with exactly
one coordinate zero gives F(p) = p^2 - 9p + 8 - L(p-1).  The prime
p = 3 contributes 2.  All values of L are found by enumerating the
pairs (L, M) with (L^2 + 27M^2)/4 prime below 6,000,000, in an
embedded C helper.  This gives F(5) = 12 and F(7) = 0.

Answer: 4714126766770661630
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 6000000;
    unsigned char *composite = calloc(N, 1);
    int *Lval = calloc(N, sizeof(int));
    if (!composite || !Lval) return 1;
    composite[0] = composite[1] = 1;
    for (int i = 2; (long long)i * i < N; i++) {
        if (!composite[i]) {
            for (int j = i * i; j < N; j += i) composite[j] = 1;
        }
    }
    for (int M = 0; 27LL * M * M < 4LL * N; M++) {
        for (int L = -5000; L <= 5000; L++) {
            if (((L % 3) + 3) % 3 != 2) continue;
            long long numerator = 1LL * L * L + 27LL * M * M;
            if (numerator % 4 != 0) continue;
            long long p = numerator / 4;
            if (p < 2 || p >= N || composite[p]) continue;
            Lval[p] = L;
        }
    }
    unsigned __int128 total = 0;
    for (int p = 2; p < N; p++) {
        if (composite[p]) continue;
        long long f;
        if (p == 3) {
            f = 2;
        } else if (p % 3 == 2) {
            f = 1LL * (p - 1) * (p - 2);
        } else {
            long long L = Lval[p];
            f = 1LL * p * p - 9LL * p + 8 - L * (p - 1);
        }
        total += (unsigned __int128)f;
    }
    char buf[64];
    int pos = 0;
    if (total == 0) buf[pos++] = '0';
    while (total > 0) {
        buf[pos++] = '0' + (int)(total % 10);
        total /= 10;
    }
    for (int i = pos - 1; i >= 0; i--) putchar(buf[i]);
    putchar('\n');
    return 0;
}
"""


def compute(limit: int) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", str(binary), str(source)], check=True)
        output = subprocess.run(
            [str(binary), str(limit)], check=True, capture_output=True, text=True
        ).stdout.strip()
    return int(output)


def solve() -> int:
    answer = compute(6_000_000)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

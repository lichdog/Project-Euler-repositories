"""Project Euler 810: the five-millionth XOR-prime.
https://projecteuler.net/problem=810

Approach: XOR-primes are irreducible polynomials over GF(2) written in
binary.  Counting by degree puts the target below 2^27, so an embedded C
sieve marks carryless products p (x) q for odd irreducible p of degree
at most 13 and odd monic q of complementary degree.  Enumerating q by a
Gray code over its free bits updates each product by one XOR.

Answer: 124136381
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(void) {
    const int MAXN = 1 << 27;
    unsigned char *comp = calloc(MAXN / 2, 1);
    long long count = 1; /* the prime 2 */
    for (int p = 3; p < MAXN; p += 2) {
        if (comp[p >> 1]) continue;
        if (++count == 5000000) { printf("%d\n", p); return 0; }
        int degp = 31 - __builtin_clz(p);
        if (degp > 13) continue;
        for (int dq = 1; dq <= 26 - degp; dq++) {
            int total = 1 << (dq - 1);
            int q = (1 << dq) | 1;
            int prod = 0;
            for (int i = 0; i <= dq; i++) if (q >> i & 1) prod ^= p << i;
            if (prod < MAXN) comp[prod >> 1] = 1;
            int prevgray = 0;
            for (int i = 1; i < total; i++) {
                int gray = i ^ (i >> 1);
                int pos = __builtin_ctz(gray ^ prevgray) + 1;
                q ^= 1 << pos;
                prod ^= p << pos;
                if (prod < MAXN) comp[prod >> 1] = 1;
                prevgray = gray;
            }
        }
    }
    return 1;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout.strip()
    ans = int(out)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

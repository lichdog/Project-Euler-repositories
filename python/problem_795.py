"""Alternating gcd sum.

https://projecteuler.net/problem=795

Approach: write gcd(n, i^2) = sum_{d | n, d | i^2} phi(d).  For a given d,
d | i^2 iff m(d) | i, where m(d) = product p^ceil(e_p(d)/2).  The inner
alternating sum over multiples i of m(d) up to n is floor(n/m(d)) when
m(d) is even, and -(floor(n/m(d)) mod 2) when m(d) is odd.  Summing over
n <= N and swapping the order of summation gives a divisor summatory over
d <= N with about N log N terms, evaluated by an embedded C helper that
sieves phi(d) and m(d).

Answer: 955892601606483
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    int *phi = malloc((N + 1) * sizeof(int));
    int *mval = malloc((N + 1) * sizeof(int));
    int *primes = malloc((N + 1) * sizeof(int));
    int *expv = calloc(N + 1, sizeof(int));
    char *comp = calloc(N + 1, 1);
    int np = 0;
    phi[0] = 0; phi[1] = 1; mval[1] = 1;
    for (int i = 2; i <= N; i++) {
        if (!comp[i]) { primes[np++] = i; phi[i] = i - 1; expv[i] = 1; mval[i] = i; }
        for (int j = 0; j < np; j++) {
            long long p = primes[j];
            if (i * p > N) break;
            comp[i * p] = 1;
            if (i % p == 0) {
                phi[i * p] = phi[i] * (int)p;
                expv[i * p] = expv[i] + 1;
                // m multiplies by p when exponent becomes odd->even? 
                // ceil(e/2): e=1->1,2->1,3->2,4->2: multiply when new e odd
                mval[i * p] = mval[i] * ((expv[i * p] % 2 == 1) ? (int)p : 1);
                break;
            } else {
                phi[i * p] = phi[i] * (int)(p - 1);
                expv[i * p] = 1;
                mval[i * p] = mval[i] * (int)p;
            }
        }
    }
    long long total = 0;
    for (int d = 1; d <= N; d++) {
        int m = mval[d];
        long long ph = phi[d];
        if (m % 2 == 0) {
            for (int n = d; n <= N; n += d) {
                total += ph * (n / m);
            }
        } else {
            for (int n = d; n <= N; n += d) {
                if ((n / m) & 1) total -= ph;
            }
        }
    }
    printf("%lld\n", total);
    return 0;
}
"""


def G(N: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "altgcd.c")
        exe = os.path.join(td, "altgcd")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(N)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = G(12345678)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

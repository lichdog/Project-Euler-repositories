"""Sum over reciprocal pairs.

https://projecteuler.net/problem=784

Approach: if r is the common inverse residue, write d = p - r.  The two
congruences give p = r + d and q = r + (r^2 - 1)/d, where d divides
r^2 - 1 and 1 <= d <= min(r - 1, N - r); every such pair (r, d) gives a
reciprocal pair with p + q = 2r + d + (r^2 - 1)/d.  A smallest-prime-factor
sieve up to N + 1 factors (r-1)(r+1) for each r and enumerates its
divisors; this is done by a small embedded C helper.

Answer: 5833303012576429231
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    int LIM = (int)N + 2;
    int *spf = malloc((LIM + 1) * sizeof(int));
    for (int i = 0; i <= LIM; i++) spf[i] = i;
    for (int i = 2; (long long)i * i <= LIM; i++) if (spf[i] == i) {
        for (int j = i * i; j <= LIM; j += i) if (spf[j] == j) spf[j] = i;
    }
    long long total = 0;
    long long divisors[8192];
    for (long long r = 2; r < N; r++) {
        // factor (r-1)(r+1), merging prime exponents
        int primes[16]; int exps[16]; int np = 0;
        for (int side = 0; side < 2; side++) {
            long long x = side ? r + 1 : r - 1;
            while (x > 1) {
                int p = spf[x]; int e = 0;
                while (x % p == 0) { x /= p; e++; }
                int found = -1;
                for (int i = 0; i < np; i++) if (primes[i] == p) found = i;
                if (found >= 0) exps[found] += e;
                else { primes[np] = p; exps[np] = e; np++; }
            }
        }
        int nd = 1; divisors[0] = 1;
        for (int i = 0; i < np; i++) {
            int cur = nd; long long mult = 1;
            for (int e = 1; e <= exps[i]; e++) {
                mult *= primes[i];
                for (int j = 0; j < cur; j++) divisors[nd++] = divisors[j] * mult;
            }
        }
        long long dmax = r - 1 < N - r ? r - 1 : N - r;
        long long r2m1 = r * r - 1;
        for (int i = 0; i < nd; i++) {
            long long d = divisors[i];
            if (d <= dmax) total += 2 * r + d + r2m1 / d;
        }
    }
    printf("%lld\n", total);
    return 0;
}
"""


def F(N: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "recip.c")
        exe = os.path.join(td, "recip")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(N)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = F(2_000_000)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

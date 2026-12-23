"""Primitive solutions of a symmetric Diophantine equation.

https://projecteuler.net/problem=785

Approach: with a = y-x, b = z-y, s = x+y+z the equation becomes
64(a^2+ab+b^2) = 19 s^2, so s = 8t and (a/t, b/t) is a rational point on
A^2+AB+B^2 = 19.  Parametrising that conic by a slope r/q in lowest terms
gives, for coprime 1 <= r < q,
    x0 = 3r^2 - 8rq + 5q^2,  y0 = 5r^2 - 2rq,  z0 = 3q^2 + 2rq,
and the primitive ordered solution is (x0, y0, z0)/g where
g = gcd(x0, y0, z0) is 19 if r = 8q (mod 19) and 1 otherwise (a prime
dividing all three forms must be 19).  The ordering x <= y is
2r^2 + 6rq - 5q^2 >= 0, and x+y+z = 8(r^2 - rq + q^2)/g.  Enumerating
the roughly 10^8 admissible (r, q) pairs is done by an embedded C helper.

Answer: 29526986315080920
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static long long llgcd(long long a, long long b) {
    while (b) { long long t = a % b; a = b; b = t; }
    return a;
}
int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    // z0 = q(2r+3q) > 3q^2 and z0 <= 19N
    long long qmax = (long long)sqrt((long double)19.0L * N / 3.0L) + 2;
    __int128 total = 0;
    for (long long q = 2; q <= qmax; q++) {
        // r/q >= (sqrt(76)-6)/4 = 0.679449...
        long long rmin = (long long)(q * 0.6794494717703373L);
        if (rmin < 1) rmin = 1;
        while (2*rmin*rmin + 6*rmin*q - 5*q*q < 0) rmin++;
        while (rmin > 1 && 2*(rmin-1)*(rmin-1) + 6*(rmin-1)*q - 5*q*q >= 0) rmin--;
        // For large q only r = 8q (mod 19), giving g = 19, can satisfy
        // z0 <= 19N with z0 > N; step through that residue class then.
        long long rstart = rmin, rstep = 1;
        if (3*q*q + 2*rmin*q > N) {
            long long want = ((8*q) % 19 + 19) % 19;
            rstart = rmin + ((want - rmin) % 19 + 19) % 19;
            rstep = 19;
        }
        for (long long r = rstart; r < q; r += rstep) {
            long long z0 = 3*q*q + 2*r*q;
            if (z0 > 19 * N) break;
            int g19 = ((r - 8*q) % 19 == 0);
            if (z0 > N * (g19 ? 19 : 1)) continue;
            if (llgcd(r, q) != 1) continue;
            long long s = 8 * (r*r - r*q + q*q) / (g19 ? 19 : 1);
            total += s;
        }
    }
    long long hi = (long long)(total / 1000000000);
    long long lo = (long long)(total % 1000000000);
    if (hi) printf("%lld%09lld\n", hi, lo);
    else printf("%lld\n", lo);
    return 0;
}
"""


def S(N: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sym.c")
        exe = os.path.join(td, "sym")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run(
            [exe, str(N)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = S(10**9)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

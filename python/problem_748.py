"""Upside Down Diophantine Equation.

Last nine digits of the sum of x+y+z over primitive positive solutions
of 1/x^2+1/y^2=13/z^2 with x<=y and x,y,z<=10^16.

Approach: primitive solutions are x=qr, y=pr, z=pq where p^2+q^2=13r^2
with gcd(p,q)=1.  Writing u=m^2-n^2, v=2mn, r=m^2+n^2 for coprime
m>n of opposite parity and composing with 13=3^2+2^2 in the Gaussian
integers gives (p,q) = (|3u-2v|,|2u+3v|) or (|3u+2v|,|2u-3v|), each
primitive solution exactly once (the n=0 duplicate is skipped).
The bound r <= (2*10^32/13)^(1/4) makes m<=4450, so enumeration in C
is trivial.  It reproduces S(100)=124, S(1000)=1470, S(10^5)=2340084.

Answer: 276402862
https://projecteuler.net/problem=748
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
typedef __int128 i128;
static ll gcdll(ll a, ll b){ while(b){ ll t=a%b; a=b; b=t; } return a; }
static ll solve_n(ll N) {
    long double rmax = powl(2.0L * (long double)N * (long double)N / 13.0L, 0.25L) + 2.0L;
    ll mmax = (ll)sqrtl(rmax) + 2;
    i128 total = 0;
    for (ll m = 1; m <= mmax; m++) {
        for (ll n = 0; n < m; n++) {
            if (gcdll(m, n) != 1) continue;
            if (((m - n) & 1) == 0) continue;
            ll u = m*m - n*n, v = 2*m*n, r = m*m + n*n;
            ll ps[2] = { llabs(3*u - 2*v), llabs(3*u + 2*v) };
            ll qs[2] = { llabs(2*u + 3*v), llabs(2*u - 3*v) };
            for (int i = 0; i < 2; i++) {
                if (i == 1 && n == 0) continue; /* duplicate */
                ll p = ps[i], q = qs[i];
                if (!p || !q || gcdll(p, q) != 1) continue;
                ll small = p < q ? p : q, big = p < q ? q : p;
                i128 x = (i128)small * r, y = (i128)big * r, z = (i128)p * q;
                if (x <= N && y <= N && z <= N) total += x + y + z;
            }
        }
    }
    return (ll)(total % 1000000000);
}
int main(void) {
    if (solve_n(100) != 124) return 1;
    if (solve_n(1000) != 1470) return 1;
    if (solve_n(100000) != 2340084) return 1;
    printf("%09lld\n", solve_n(10000000000000000LL));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", src, "-o", exe, "-lm"],
                       check=True)
        out = subprocess.check_output([exe], text=True).strip()
    print(out)
    return out


if __name__ == "__main__":
    solve()

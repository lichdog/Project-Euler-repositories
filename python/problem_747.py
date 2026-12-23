"""Triangular Pizza.

Sum over n=3..10^8 of the number of ways to cut a triangular pizza into
n equal-area triangles by cuts from an interior point, modulo
1,000,000,007.

Approach: a sector between consecutive cuts is a triangle either when
its endpoints lie on one side, or when it spans a vertex and the two
endpoints are collinear with the centre point (a cut-off corner).
Writing p,q,r for n times the barycentric coordinates of the centre,
a sector spanning a vertex forces a product condition such as
u(1-u)=qr/n for the offset u of the cut endpoints.  Two or more
cut-off corners are impossible for n>2 (the resulting equations
contradict (1-a)^2+b^2 >= ((1-a)+b)^2/2 and a similar bound), so either
all three vertices are cut endpoints -- C(n-1,2) compositions of n into
the numbers of pieces on the three sides -- or exactly one corner is
cut off.  For a specified corner, with p pieces on the opposite side
and Q,R pieces on the adjacent sides (p+Q+R=n-1), the offset satisfies
a quadratic with discriminant p^2-4nQR, giving 1 solution when exactly
one of Q,R is zero, and 2/1/0 solutions for Q,R>0 according as the
discriminant is positive/zero/negative.  Summing over n swaps the
count to a double sum over Q,R (using symmetry Q<=R) of how many p
satisfy p > 2QR + 2*sqrt(QR(Q+1)(R+1)), evaluated in C with OpenMP.
This reproduces Psi(10)=345 and Psi(1000)=172166601.

Answer: 681813395
https://projecteuler.net/problem=747
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
typedef long long ll;
typedef __int128 i128;
static inline ll isqrt_ll(ll x) {
    ll r = (ll)sqrt((double)x);
    while ((i128)(r+1)*(r+1) <= x) r++;
    while ((i128)r*r > x) r--;
    return r;
}
int main(int argc, char **argv) {
    ll N = atoll(argv[1]);
    ll imax = (ll)sqrt((double)N) + 2;
    i128 A = 0;
    ll B = 0;
    #pragma omp parallel reduction(+:A,B)
    {
        #pragma omp for schedule(dynamic,1)
        for (ll i = 1; i <= imax; i++) {
            for (ll j = i; ; j++) {
                ll M = i*j*(i+1)*(j+1);
                ll sq = isqrt_ll(M);
                ll t = 2*sq + (((i128)(2*sq+1)*(2*sq+1) <= 4*(i128)M) ? 1 : 0);
                ll U = N - i - j - 1 - (2*i*j + t);
                if (U < 0) break;
                ll mult = (j == i ? 1 : 2);
                if (U > 0) A += (i128)mult * U;
                if (sq*sq == M && 2*i*j + 2*sq + i + j + 1 <= N) B += mult;
            }
        }
    }
    const ll MOD = 1000000007LL;
    i128 comp = (i128)N*(N-1)*(N-2)/6;          /* sum of C(n-1,2) */
    i128 s = (i128)(N-1)*(N-2);                  /* sum of (2n-4) */
    i128 total = comp + 3*(s + 2*A + B);
    printf("%lld\n", (ll)(total % MOD));
    return 0;
}
"""


def _run(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", "-fopenmp", src,
                        "-o", exe, "-lm"], check=True)
        return int(subprocess.check_output([exe, str(n)], text=True))


def solve():
    assert _run(10) == 345
    assert _run(1000) == 172166601
    ans = _run(10 ** 8)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

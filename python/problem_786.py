"""Billiard traces in a quadrilateral returning to a corner.

https://projecteuler.net/problem=786

Approach: place the quadrilateral at A=(0,0), B=(1,0), C=(1,sqrt(3)),
D=(-1/2,sqrt(3)/2), and use coordinates in the basis e1=(1,0),
e2=(1/2,sqrt(3)/2).  Unfolding the billiard by reflecting the
quadrilateral, a trace from A becomes a straight segment to another
copy of A.  The copies of A are the points (2x, 2y) in this basis
with y > 0, x + y > 0 and x - y not congruent to 2 modulo 3; the
segment gives a genuine trace (no earlier corner) exactly when
gcd(x, y) = 1 and x = y (mod 3).  Counting the edge crossings of
the segment in the reflected tiling gives the bounce count:
  * x, y >= 1:  2*max(x, y) + floor(4*(min(x, y) - 1)/3);
  * x = -u < 0, y = u + v with u, v >= 1:
        2(u + v) - 2 - 2*min(floor((u - 1)/3), floor((v - 1)/3)),
    with gcd(u, v) = 1 and 2u + v = 0 (mod 3).
Writing the smaller variable as 3k + r (r = 1 or 2; r = 0 is
impossible for a primitive pair) and the difference of the variables
as 3a reduces both cases to counting pairs k >= 0, a >= 1 with
10k + 6a <= T and gcd(3k + r, a) = 1, for T = N - 2 (r = 1) and
T = N - 5, N - 6 (r = 2).  With the two diagonal traces this gives
B(N) = 2 + 4*S_1(N-2) + 2*S_2(N-5) + 2*S_2(N-6).

Each S_r(T) is evaluated by Mobius inversion over d | a: then
3k = -r (mod d), so 3 does not divide d and k is determined modulo
d, leaving a triangular lattice-point count
F(U) = #{k >= 0, a >= 1 : 10k + 6a <= U}, a quadratic
quasi-polynomial in U of period 30.  An embedded C helper sieves
mu(d) up to 3N/28 (beyond which F vanishes) and sums the three
series.

Answer: 45594532839912702
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static const int Ctab[15] = {30,20,8,24,8,20,30,8,14,18,20,20,18,14,8};
static inline ll Fcount(ll U) {
    if (U < 6) return 0;
    ll W = (U - 6) / 2;
    return (W * W + 9 * W + Ctab[W % 15]) / 30;
}
int main(int argc, char **argv) {
    ll N = atoll(argv[1]);
    int D = (int)(3 * N / 28 + 10);
    signed char *mu = malloc(D + 1);
    unsigned char *comp = calloc(D + 1, 1);
    for (int i = 0; i <= D; i++) mu[i] = 1;
    mu[0] = 0;
    for (int i = 2; i <= D; i++) {
        if (comp[i]) continue;
        if ((ll)i * i <= D)
            for (ll j = 1LL * i * i; j <= D; j += i) comp[j] = 1;
        for (int j = i; j <= D; j += i) mu[j] = -mu[j];
        ll sq = 1LL * i * i;
        if (sq <= D)
            for (ll j = sq; j <= D; j += sq) mu[j] = 0;
    }
    ll Ts[3] = {N - 2, N - 5, N - 6};
    int rs[3] = {1, 2, 2};
    __int128 sums[3] = {0, 0, 0};
    for (int d = 1; d <= D; d++) {
        int mu_d = mu[d];
        if (!mu_d) continue;
        int dmod = d % 3;
        if (dmod == 0) continue;
        for (int t = 0; t < 3; t++) {
            int r = rs[t];
            int s = (dmod == 1 ? r : 3 - r);
            ll Td = (3 * Ts[t] - 10LL * s * d + 10 * r) / (3LL * d);
            if (Td >= 6) sums[t] += mu_d * Fcount(Td);
        }
    }
    __int128 total = 2 + 4 * sums[0] + 2 * sums[1] + 2 * sums[2];
    char buf[64];
    int pos = 63;
    buf[pos] = 0;
    if (total == 0) buf[--pos] = '0';
    while (total > 0) {
        buf[--pos] = '0' + (int)(total % 10);
        total /= 10;
    }
    printf("%s\n", buf + pos);
    return 0;
}
"""


def B(N: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "billiard.c")
        exe = os.path.join(td, "billiard")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(N)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = B(10**9)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

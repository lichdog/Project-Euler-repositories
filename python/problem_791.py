"""Sum over quadruples whose average is twice their variance.

https://projecteuler.net/problem=791

Approach: for a <= b <= c <= d with sum s, average = 2 * variance is
s^2 + 2s = 4(a^2 + b^2 + c^2 + d^2).  Put p = a + d, q = b + c,
v = d - a, w = c - b and u = p - q.  The equation becomes
u^2 + 2v^2 + 2w^2 = 2s, so u is even, u = 2t, and
s = v^2 + w^2 + 2t^2 with v, w of the same parity.  The ordering
a <= b <= c <= d is equivalent to w <= v and |2t| <= v - w, and
p = (v^2 + w^2)/2 + t^2 + t, so a >= 1 and d <= n become bounds on
t(t + 1).  For v >= 4 the lower bound is automatic; the upper bound
either allows all |t| <= (v - w)/2 or restricts t to the symmetric
interval [-R - 1, R] where R(R + 1) <= U < (R + 1)(R + 2).  Summing
s over t in closed form and iterating over the O(n) pairs (v, w) in
an embedded C helper gives S(n) exactly (in 128-bit integer
arithmetic) before reducing modulo 433494437.

Answer: 404890862
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
int main(int argc, char **argv) {
    ll n = atoll(argv[1]);
    __int128 total = 0;
    for (ll v = 0; ; v++) {
        if (v > 0 && v * v / 2 + v > 2 * n) break;
        ll wmax2 = 4 * n - 2 * v - v * v;
        ll wmax = (ll)sqrt((long double)wmax2);
        while ((wmax + 1) * (wmax + 1) <= wmax2) wmax++;
        while (wmax * wmax > wmax2) wmax--;
        ll w = wmax < v ? wmax : v;
        if ((w & 1) != (v & 1)) w--;
        for (; w >= 0; w -= 2) {
            ll K = v * v + w * w;
            ll C = K / 2;
            ll T = (v - w) / 2;
            ll U = 2 * n - C - v;
            ll L = 2 - C + v;
            if (U < 0) continue;
            if (v < 10) {
                for (ll t = -T; t <= T; t++)
                    if (t * (t + 1) >= L && t * (t + 1) <= U)
                        total += K + 2 * t * t;
            } else if (U >= T * (T + 1)) {
                total += (__int128)(2 * T + 1) * K
                       + 2 * (__int128)T * (T + 1) * (2 * T + 1) / 3;
            } else {
                ll R = (ll)((sqrt((long double)(1 + 4 * U)) - 1) / 2);
                while ((R + 1) * (R + 2) <= U) R++;
                while (R * (R + 1) > U) R--;
                __int128 sumsq = 2 * (__int128)R * (R + 1) * (2 * R + 1) / 6
                               + (__int128)(R + 1) * (R + 1);
                total += (__int128)(2 * R + 2) * K + 2 * sumsq;
            }
        }
    }
    printf("%lld\n", (ll)(total % 433494437LL));
    return 0;
}
"""


def S(n: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "avg.c")
        exe = os.path.join(td, "avg")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run(
            [exe, str(n)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = S(10**8)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Card stacking game: counting losing initial positions.

https://projecteuler.net/problem=798

Approach: the suits are independent piles, so we need the Grundy number
of one suit.  For a visible set V in [n], let N be the largest undealt
card, V0 the visible cards below N, y = min V0, t = |V0|.  The Grundy
number is 0 if V0 is empty; N-y-t+1 if V0 is contained in one parity
class; and min(N-y-t+1, z-y-1+phase) if V0 is mixed, where z is the
smallest visible card of opposite parity to y and
phase = 1 - ((N+y+t) mod 2).  Counting visible sets by these parameters
gives, for the number c_n(g) of one-suit positions with Grundy number g,
the generating-function relation C_g(x) = x^4/(1-x)^2 * C_{g-4}(x) for
g >= 5, with explicit base cases g = 1, 3.  Hence for odd g = 4k+1,
    c_n(g) = sum_{i>=2k} binom(M, i) + binom(M, 2k+1),  M = n-2k-2,
and for g = 4k+3,
    c_n(g) = sum_{i>=2k} binom(M, i) + binom(M, 2k+2) - binom(M, 2k),
    M = n-2k-3,
while c_n(0) = 2^(n-2)+2 and c_n(2k) = c_{n-1}(2k-1) for k >= 1.
The binomial tail sums are updated in O(1) per k (stepping M down by 2
and the threshold up by 2), giving all c_n(g) in O(n).  Finally the
number of s-tuples of suits with xor of Grundy numbers 0 is obtained by
a Walsh-Hadamard transform: transform, raise to the s-th power pointwise,
inverse transform.  All of this is done by an embedded C helper.

Answer: 132996198
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
static const long long MOD = 1000000007LL;
static long long modpow(long long a, long long e) {
    long long r = 1;
    a %= MOD; if (a < 0) a += MOD;
    while (e) { if (e & 1) r = r * a % MOD; a = a * a % MOD; e >>= 1; }
    return r;
}
static int *inv_int;
static int *cnt;      // c_n(g), size L
static int n_global;

// Fill odd Grundy counts for an N-card suit.
// If shift == 0: cnt[g] = c_N(g) for odd g < n_global.
// If shift == 1: cnt[g+1] = c_N(g) for odd g < N (used for even counts).
static void fill_odd(int N, int shift) {
    for (int r = 1; r <= 3; r += 2) {
        int c0 = (r == 1) ? 2 : 3;
        int M = N - c0;
        if (M < 0) continue;
        long long T = modpow(2, M);   // tail sum sum_{i>=0} binom(M,i)
        long long u = 1;              // binom(M, 2k), k = 0
        for (int k = 0; ; k++) {
            int g = 4 * k + r;
            if (shift == 0 && g >= n_global) break;
            if (shift == 1 && g >= N) break;
            long long E;
            if (r == 1) {
                E = u * (M - 2 * k) % MOD * inv_int[2 * k + 1] % MOD;
            } else {
                E = (u * (M - 2 * k) % MOD * (M - 2 * k - 1) % MOD
                     * inv_int[2 * k + 1] % MOD * inv_int[2 * k + 2] % MOD
                     - u) % MOD;
            }
            long long val = (T + E) % MOD;
            if (val < 0) val += MOD;
            cnt[g + shift] = (int)val;
            int gnext = 4 * (k + 1) + r;
            if (shift == 0 && gnext >= n_global) break;
            if (shift == 1 && gnext >= N) break;
            // update u = binom(M,2k) -> binom(M-2,2k+2)
            long long ratio = (long long)(M - 2 * k) * (M - 2 * k - 1) % MOD
                * (M - 2 * k - 2) % MOD * (M - 2 * k - 3) % MOD;
            ratio = ratio * inv_int[M] % MOD * inv_int[M - 1] % MOD
                * inv_int[2 * k + 1] % MOD * inv_int[2 * k + 2] % MOD;
            long long u_next = u * ratio % MOD;
            // correction terms binom(M-2, 2k-2 .. 2k+1)
            int D = M - 2, rr = 2 * k + 2;
            long long b1 = u_next * rr % MOD * inv_int[D - rr + 1] % MOD;
            long long b2 = b1 * (rr - 1) % MOD * inv_int[D - rr + 2] % MOD;
            long long b3 = (rr >= 2) ? b2 * (rr - 2) % MOD * inv_int[D - rr + 3] % MOD : 0;
            long long b4 = (rr >= 3) ? b3 * (rr - 3) % MOD * inv_int[D - rr + 4] % MOD : 0;
            long long corr = (b4 + 3 * b3 + 4 * b2 + 4 * b1) % MOD;
            T = (T - corr) % MOD * inv_int[4] % MOD;
            if (T < 0) T += MOD;
            u = u_next;
            M -= 2;
        }
    }
}

int main(int argc, char **argv) {
    int n = atoi(argv[1]);
    long long s = atoll(argv[2]);
    n_global = n;
    int L = 1;
    while (L < n) L <<= 1;
    cnt = calloc(L, sizeof(int));
    inv_int = malloc((n + 10) * sizeof(int));
    inv_int[1] = 1;
    for (int i = 2; i < n + 10; i++)
        inv_int[i] = (int)(MOD - MOD / i * inv_int[MOD % i] % MOD);
    cnt[0] = (int)((modpow(2, n - 2) + 2) % MOD);
    fill_odd(n, 0);
    if (n >= 2) fill_odd(n - 1, 1);
    // Walsh-Hadamard transform
    for (int len = 1; len < L; len <<= 1) {
        for (int i = 0; i < L; i += 2 * len) {
            for (int j = 0; j < len; j++) {
                int u = cnt[i + j], v = cnt[i + j + len];
                int x = u + v; if (x >= MOD) x -= (int)MOD;
                int y = u - v; if (y < 0) y += (int)MOD;
                cnt[i + j] = x;
                cnt[i + j + len] = y;
            }
        }
    }
    for (int i = 0; i < L; i++) cnt[i] = (int)modpow(cnt[i], s);
    for (int len = 1; len < L; len <<= 1) {
        for (int i = 0; i < L; i += 2 * len) {
            for (int j = 0; j < len; j++) {
                int u = cnt[i + j], v = cnt[i + j + len];
                int x = u + v; if (x >= MOD) x -= (int)MOD;
                int y = u - v; if (y < 0) y += (int)MOD;
                cnt[i + j] = x;
                cnt[i + j + len] = y;
            }
        }
    }
    long long ans = cnt[0] * modpow(L, MOD - 2) % MOD;
    printf("%lld\n", ans);
    return 0;
}
"""


def C(n: int, s: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "cards.c")
        exe = os.path.join(td, "cards")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(n), str(s)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = C(10**7, 10**7)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

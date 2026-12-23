"""Bézout's game: counting winning positions.

https://projecteuler.net/problem=787

Approach: a move from (a, b) goes to a Farey neighbour (a', b') with
|b a' - a b'| = 1, a' <= a, b' <= b (or wins at once if a = 1 or b = 1).
The two neighbours are the Stern-Brocot parents, and an induction on
a + b using their mediant relation shows the losing positions are exactly
those with min(a, b) even.  Hence, with N = 10^9,
    H(N) = sum_{s=2}^N phi(s) - 2 * #{a < b, a even, b odd,
                                        gcd(a, b) = 1, a + b <= N}.
The second count is, by Möbius inversion over odd d,
    sum_{d odd} mu(d) f(floor(N/d)),
    f(M) = floor(T^2/4), T = floor((M-1)/2).
Summatory phi and Mertens values at floor(N/i) are computed by Du Jiao
sieving (linear sieve to 5*10^6 plus grouping), and the odd Mertens
values via M_odd(x) = M(x) + M_odd(x/2).  An embedded C helper does this.

Answer: 202642367520564145
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static long long N;
static int LIM;
static long long *prefPhi;
static int *prefMu;
static int *prefMuOdd;
static long long *memoPhi;
static long long *memoMertens;
static char *visPhi;
static char *visMertens;
static int memoSize;

// S_phi(floor(N/idx))
static long long S_phi_idx(long long idx) {
    long long x = N / idx;
    if (x <= LIM) return prefPhi[x];
    if (visPhi[idx]) return memoPhi[idx];
    __int128 ans = (__int128)x * (x + 1) / 2;
    for (long long l = 2, r; l <= x; l = r + 1) {
        long long q = x / l;
        r = x / q;
        long long sub = (q <= LIM) ? prefPhi[q] : S_phi_idx(idx * l);
        ans -= (__int128)(r - l + 1) * sub;
    }
    visPhi[idx] = 1;
    memoPhi[idx] = (long long)ans;
    return memoPhi[idx];
}

// Mertens M(floor(N/idx))
static long long Mertens_idx(long long idx) {
    long long x = N / idx;
    if (x <= LIM) return prefMu[x];
    if (visMertens[idx]) return memoMertens[idx];
    long long ans = 1;
    for (long long l = 2, r; l <= x; l = r + 1) {
        long long q = x / l;
        r = x / q;
        long long sub = (q <= LIM) ? prefMu[q] : Mertens_idx(idx * l);
        ans -= (r - l + 1) * sub;
    }
    visMertens[idx] = 1;
    memoMertens[idx] = ans;
    return ans;
}

// sum_{odd d <= floor(N/idx)} mu(d)
static long long Modd_idx(long long idx) {
    long long x = N / idx;
    if (x <= LIM) return prefMuOdd[x];
    return Mertens_idx(idx) + Modd_idx(2 * idx);
}

int main(int argc, char **argv) {
    N = atoll(argv[1]);
    LIM = 5000000;
    if (LIM > N) LIM = (int)N;
    int *phi = malloc((LIM + 1) * sizeof(int));
    int *mu = malloc((LIM + 1) * sizeof(int));
    int *primes = malloc((LIM + 1) * sizeof(int));
    char *comp = calloc(LIM + 1, 1);
    int np = 0;
    phi[0] = 0; mu[0] = 0;
    if (LIM >= 1) { phi[1] = 1; mu[1] = 1; }
    for (int i = 2; i <= LIM; i++) {
        if (!comp[i]) { primes[np++] = i; phi[i] = i - 1; mu[i] = -1; }
        for (int j = 0; j < np; j++) {
            long long p = primes[j];
            if (i * p > LIM) break;
            comp[i * p] = 1;
            if (i % p == 0) { phi[i * p] = phi[i] * (int)p; mu[i * p] = 0; break; }
            phi[i * p] = phi[i] * (int)(p - 1);
            mu[i * p] = -mu[i];
        }
    }
    prefPhi = malloc((LIM + 1) * sizeof(long long));
    prefMu = malloc((LIM + 1) * sizeof(int));
    prefMuOdd = malloc((LIM + 1) * sizeof(int));
    prefPhi[0] = 0; prefMu[0] = 0; prefMuOdd[0] = 0;
    for (int i = 1; i <= LIM; i++) {
        prefPhi[i] = prefPhi[i - 1] + phi[i];
        prefMu[i] = prefMu[i - 1] + mu[i];
        prefMuOdd[i] = prefMuOdd[i - 1] + (i % 2 ? mu[i] : 0);
    }
    memoSize = (int)(N / LIM) + 5;
    memoPhi = calloc(memoSize, sizeof(long long));
    memoMertens = calloc(memoSize, sizeof(long long));
    visPhi = calloc(memoSize, 1);
    visMertens = calloc(memoSize, 1);

    long long total = S_phi_idx(1) - 1;
    __int128 Lhalf = 0;
    long long prevModd = 0;
    for (long long l = 1, r; l <= N; l = r + 1) {
        long long q = N / l;
        r = N / q;
        long long curModd = Modd_idx(q);  // r = floor(N/q)
        long long T = (q - 1) / 2;
        __int128 f = (__int128)T * T / 4;
        Lhalf += (__int128)(curModd - prevModd) * f;
        prevModd = curModd;
    }
    __int128 H = total - 2 * Lhalf;
    long long hi = (long long)(H / 1000000000);
    long long lo = (long long)(H % 1000000000);
    if (hi) printf("%lld%09lld\n", hi, lo);
    else printf("%lld\n", lo);
    return 0;
}
"""


def H(N: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "bezout.c")
        exe = os.path.join(td, "bezout")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(N)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = H(10**9)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

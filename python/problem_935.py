"""Problem 935: Rolling Square.

Approach: Put L = 1/b and look at the square when it is flush with a wall.
If gamma is the (normalised) gap behind it, successive wall-to-wall
transitions are governed by gamma -> sqrt(1 - {r-gamma}^2), where
r is the fractional part of L-1 (with r = L-1 when b > 1/2).  The square
first returns to its starting corner exactly when this orbit hits r at an
index K = 3 (mod 4).  Writing p-1 for the first index with gamma = r gives
a period-p orbit; such orbits are indexed by an integer a with
1 <= a < p and gcd(a, p) = 1 (a-1 of the gamma values in a period exceed
r), together with an integer m0 >= 0 giving L = 1 + m0 + r (m0 = 0 is the
case b > 1/2).  With t = 4/gcd(p, 4) one has K+1 = pt and the return takes
exactly t*(p*(m0+2)-a-1) steps; the remaining case r = 0 (b = 1/(1+m0))
fits the same formula with p = a = 1.  Substituting q = m0+2 and
s = pq-a-1 turns the count of returning b within N steps into the number
of pairs (p, s) with 1 <= p <= s, t(p)*s <= N and gcd(p, s+1) = 1, where
t(p) = 4/gcd(p, 4).  Splitting p by its residue mod 4 and applying
Moebius inversion over d = gcd(p, s+1) reduces each class to an elementary
arithmetic-progression count, summed in C over a Moebius sieve up to 10^8.
Answer: 759908921637225
Link: https://projecteuler.net/problem=935
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
typedef __int128 i128;

/* Pairs p' < u' <= V with p' odd. */
static ll contrib_odd(ll V) {
    if (V < 2) return 0;
    ll k = V / 2;
    return k * (V - k);
}
/* Pairs p' < u' <= V with d*p' = 2 (mod 4), dmod4 = d mod 4. */
static ll contrib_2mod4(ll V, int dmod4) {
    if (V < 2 || dmod4 == 0) return 0;
    if (dmod4 == 2) { ll k = V / 2; return k * (V - k); }
    ll k = (V + 1) / 4;
    return k * (V - 2 * k);
}
/* Pairs p' < u' <= V with d*p' = 0 (mod 4), dmod4 = d mod 4. */
static ll contrib_0mod4(ll V, int dmod4) {
    if (V < 2) return 0;
    if (dmod4 == 0) return V * (V - 1) / 2;
    if (dmod4 == 2) { ll k = (V - 1) / 2; return k * (V - k - 1); }
    ll k = (V - 1) / 4;
    return k * (V - 2 * k - 2);
}

static ll count_F(ll N) {
    /* u = s+1 ranges: p odd -> u <= N/4+1, p = 2 mod 4 -> u <= N/2+1,
       p = 0 mod 4 -> u <= N+1. */
    ll U1 = N / 4 + 1, U2 = N / 2 + 1, U3 = N + 1;
    int LIM = (int)U3;
    signed char *mu = malloc(LIM + 1);
    unsigned char *comp = calloc(LIM + 1, 1);
    int *primes = malloc(sizeof(int) * (LIM / 10 + 100));
    int pc = 0;
    mu[1] = 1;
    for (int i = 2; i <= LIM; i++) {
        if (!comp[i]) { primes[pc++] = i; mu[i] = -1; }
        for (int j = 0; j < pc; j++) {
            long long v = 1LL * i * primes[j];
            if (v > LIM) break;
            comp[v] = 1;
            if (i % primes[j] == 0) { mu[v] = 0; break; }
            mu[v] = -mu[i];
        }
    }
    i128 total = 0;
    for (int d = 1; d <= LIM; d++) {
        int m = mu[d];
        if (!m) continue;
        i128 c = 0;
        if (d <= U1 && (d & 1)) c += contrib_odd(U1 / d);
        if (d <= U2) c += contrib_2mod4(U2 / d, d & 3);
        if (d <= U3) c += contrib_0mod4(U3 / d, d & 3);
        total += m * c;
    }
    free(mu); free(comp); free(primes);
    return (ll)total;
}

int main(void) {
    printf("%lld %lld %lld\n", count_F(6), count_F(100),
           count_F(100000000LL));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    f6, f100, answer = map(int, out.stdout.split())
    assert f6 == 4
    assert f100 == 805
    return answer


if __name__ == "__main__":
    print(solve())

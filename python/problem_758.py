"""
Project Euler 758: Buckets of Water
https://projecteuler.net/problem=758

Sum, over prime pairs p < q < 1000, of the minimum number of
pourings needed to obtain one litre from buckets of capacities
2^(p^5)-1, 2^(q^5)-1 and their sum, modulo 1,000,000,007.

Approach: for capacities a < b with gcd(a, b) = 1, write
u = a^{-1} mod b and v = (ua - 1)/b.  The two directions around the
pouring cycle need 2(u + v - 1) and 2(a + b - u - v - 1) pourings
respectively, and the minimum is the answer; this matches
P(3, 5) = 4, P(7, 31) = 20 and P(1234, 4321) = 2780.  For
a = 2^A - 1, b = 2^B - 1 with A = p^5, B = q^5, put
r = A^{-1} mod B and s = (Ar - 1)/B.  Then
    u = sum_{i<r} 2^(Ai mod B),  v = 2 * sum_{j<s} 2^(Bj mod A),
and the first direction is shorter exactly when r < B/2.  Each sum
is a geometric floor sum
    S(n, m, a, b, x, y) = sum_{i<n} x^i y^floor((ai+b)/m),
evaluated modulo MOD by a reciprocity recursion: writing
y^floor(t) = 1 + (y-1) * sum_{j>=1} [floor(t) >= j] y^(j-1) and
swapping the order of summation replaces (m, a) by (a, m mod a),
like the Euclidean algorithm.  The whole computation runs in an
embedded C helper.

Answer: 331196954
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef long long ll;
typedef unsigned __int128 u128;
static const ll MOD = 1000000007LL;

static ll mulmod(ll a, ll b) {
    a %= MOD; if (a < 0) a += MOD;
    b %= MOD; if (b < 0) b += MOD;
    return (ll)((u128)a * b % MOD);
}

static ll powmod(ll a, ll e) {
    ll r = 1;
    a %= MOD; if (a < 0) a += MOD;
    while (e > 0) {
        if (e & 1) r = mulmod(r, a);
        a = mulmod(a, a);
        e >>= 1;
    }
    return r;
}

static ll geom(ll x, ll n) {
    if (n <= 0) return 0;
    if (x == 1) return n % MOD;
    return mulmod(powmod(x, n) - 1, powmod(x - 1, MOD - 2));
}

/* sum_{i=0}^{n-1} x^i y^{floor((a i + b) / m)} modulo MOD */
static ll geo_floor(ll n, ll m, ll a, ll b, ll x, ll y) {
    if (n <= 0) return 0;
    if (y == 1) return geom(x, n);
    ll A = a / m, B = b / m;
    a %= m; b %= m;
    x = mulmod(x, powmod(y, A));
    ll factor = powmod(y, B);
    if (a == 0) return mulmod(factor, geom(x, n));
    ll J = (ll)(((u128)a * (n - 1) + b) / m);
    ll inner = geo_floor(J, a, m, m - b - 1, y, x);
    ll term = (mulmod(x, inner) - mulmod(powmod(x, n), geom(y, J))) % MOD;
    ll res = (geom(x, n) + mulmod(mulmod(y - 1, powmod(1 - x, MOD - 2)), term)) % MOD;
    if (res < 0) res += MOD;
    return mulmod(factor, res);
}

static ll egcd(ll a, ll b, ll *x, ll *y) {
    if (b == 0) { *x = 1; *y = 0; return a; }
    ll x1, y1;
    ll g = egcd(b, a % b, &x1, &y1);
    *x = y1;
    *y = x1 - y1 * (a / b);
    return g;
}

static ll mod_inverse(ll a, ll mod) {
    ll x, y;
    egcd(a, mod, &x, &y);
    x %= mod;
    if (x < 0) x += mod;
    return x;
}

int main(void) {
    int primes[200], np = 0;
    for (int n = 2; n < 1000; n++) {
        int prime = 1;
        for (int d = 2; d * d <= n; d++) if (n % d == 0) prime = 0;
        if (prime) primes[np++] = n;
    }
    ll pow2[200], inv_pow2[200];
    ll fifth[200];
    for (int i = 0; i < np; i++) {
        ll p = primes[i];
        fifth[i] = p * p * p * p * p;
        pow2[i] = powmod(2, fifth[i]);
        inv_pow2[i] = powmod(pow2[i], MOD - 2);
    }
    ll total = 0;
    for (int i = 0; i < np; i++) {
        for (int j = i + 1; j < np; j++) {
            ll A = fifth[i], B = fifth[j];
            ll r = mod_inverse(A % B, B);
            ll s = (ll)(((u128)A * r - 1) / B);
            ll u = geo_floor(r, B, A, 0, pow2[i], inv_pow2[j]);
            ll v = mulmod(2, geo_floor(s, A, B, 0, pow2[j], inv_pow2[i]));
            ll contribution;
            if (2 * r < B) {
                contribution = mulmod(2, u + v - 1);
            } else {
                contribution = mulmod(2, pow2[i] + pow2[j] - u - v - 3);
            }
            total += contribution;
            if (total >= (1LL << 62)) total %= MOD;
        }
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def solve() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", str(binary), str(source)], check=True)
        output = subprocess.run(
            [str(binary)], check=True, capture_output=True, text=True
        ).stdout.strip()
    answer = int(output)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

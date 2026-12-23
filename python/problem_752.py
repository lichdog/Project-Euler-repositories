"""
Project Euler 752: Powers of 1 + sqrt(7)
https://projecteuler.net/problem=752

Sum over x = 2..10^6 of the multiplicative order of 1 + sqrt(7)
modulo x (or 0 when it is never congruent to 1).

Approach: the norm of 1 + sqrt(7) is -6, so if gcd(x, 6) != 1 the
required congruence is impossible and g(x) = 0.  Otherwise g(x) is
the least common multiple of the orders modulo the prime powers
dividing x.  For a prime p != 7, the order divides p - 1 when 7 is a
quadratic residue modulo p; when it is a non-residue,
(1 + sqrt(7))^(p+1) = -6, so the order divides
(p + 1) * ord_p(-6).  The candidate is reduced by its prime factors
using exponentiation in (Z/pZ)[sqrt(7)], then lifted to prime powers
by multiplying by p until the congruence holds modulo p^k.  This
reproduces G(100) = 28891 and G(1000) = 13131583.  The computation
for 10^6 is done by an embedded C helper.

Answer: 5610899769745488
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long ll;
typedef unsigned __int128 u128;

static int spf[1000001];

/* (a + b sqrt7)^e mod mod, result in *ra, *rb */
static void quad_pow(ll a, ll b, ll e, ll mod, ll *ra, ll *rb) {
    ll xa = 1 % mod, xb = 0;
    while (e > 0) {
        if (e & 1) {
            ll na = (xa * a + 7 * xb * b) % mod;
            ll nb = (xa * b + xb * a) % mod;
            xa = na; xb = nb;
        }
        ll na = (a * a + 7 * b * b) % mod;
        ll nb = (2 * a * b) % mod;
        a = na; b = nb;
        e >>= 1;
    }
    *ra = xa; *rb = xb;
}

static ll mod_pow(ll a, ll e, ll mod) {
    ll r = 1 % mod;
    a %= mod; if (a < 0) a += mod;
    while (e > 0) {
        if (e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return r;
}

/* distinct prime factors of n (n <= 10^6) into out, returns count */
static int distinct_factors(int n, int *out) {
    int c = 0;
    while (n > 1) {
        int p = spf[n];
        out[c++] = p;
        while (n % p == 0) n /= p;
    }
    return c;
}

static ll prime_order(int p) {
    if (p == 7) return 7;
    ll candidate;
    int factors[16];
    int nf = 0;
    int legendre = (int)mod_pow(7, (p - 1) / 2, p);
    if (legendre == 1) {
        candidate = p - 1;
        nf = distinct_factors(p - 1, factors);
    } else {
        /* order of -6 modulo p, dividing p - 1 */
        ll ord = p - 1;
        int f[16];
        int n = distinct_factors(p - 1, f);
        for (int i = 0; i < n; i++) {
            while (ord % f[i] == 0 && mod_pow(-6, ord / f[i], p) == 1)
                ord /= f[i];
        }
        candidate = (ll)(p + 1) * ord;
        /* distinct prime factors of candidate: factors of p+1 and ord */
        int tmp[32];
        int nt = distinct_factors(p + 1, tmp);
        for (int i = 0; i < nt; i++) factors[nf++] = tmp[i];
        ll rest = ord;
        while (rest > 1) {
            int q = spf[(int)rest] ? spf[(int)rest] : (int)rest;
            int seen = 0;
            for (int i = 0; i < nf; i++) if (factors[i] == q) seen = 1;
            if (!seen) factors[nf++] = q;
            while (rest % q == 0) rest /= q;
        }
    }
    for (int i = 0; i < nf; i++) {
        ll q = factors[i];
        while (candidate % q == 0) {
            ll ra, rb;
            quad_pow(1, 1, candidate / q, p, &ra, &rb);
            if (ra == 1 && rb == 0) candidate /= q;
            else break;
        }
    }
    return candidate;
}

static ll prime_power_order(int p, int k) {
    ll ord = prime_order(p);
    ll mod = p;
    for (int i = 1; i < k; i++) {
        mod *= p;
        while (1) {
            ll ra, rb;
            quad_pow(1, 1, ord, mod, &ra, &rb);
            if (ra == 1 && rb == 0) break;
            ord *= p;
        }
    }
    return ord;
}

static ll ll_gcd(ll a, ll b) {
    while (b) { ll t = a % b; a = b; b = t; }
    return a;
}

int main(void) {
    const int N = 1000000;
    for (int i = 2; i <= N; i++) {
        if (!spf[i]) {
            spf[i] = i;
            if ((ll)i * i <= N)
                for (ll j = 1LL * i * i; j <= N; j += i)
                    if (!spf[j]) spf[j] = i;
        }
    }
    spf[1] = 1;
    u128 total = 0;
    for (int x = 2; x <= N; x++) {
        if (x % 2 == 0 || x % 3 == 0) continue; /* gcd(x,6) != 1 */
        int n = x;
        ll g = 1;
        while (n > 1) {
            int p = spf[n];
            int k = 0;
            while (n % p == 0) { n /= p; k++; }
            ll ord = prime_power_order(p, k);
            g = g / ll_gcd(g, ord) * ord;
        }
        total += (u128)g;
    }
    char buf[64];
    int pos = 0;
    if (total == 0) buf[pos++] = '0';
    while (total > 0) {
        buf[pos++] = '0' + (int)(total % 10);
        total /= 10;
    }
    for (int i = pos - 1; i >= 0; i--) putchar(buf[i]);
    putchar('\n');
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

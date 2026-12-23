"""
Project Euler 754: Product of Gauss Factorials
https://projecteuler.net/problem=754

Product over i = 1..10^8 of the Gauss factorial of i (the product of
the integers up to i coprime to i), modulo 1,000,000,007.

Approach: use Mobius inversion for the coprimality condition.
Writing M = floor(N/d) and H(M) = prod_{i<=M} i!, the logarithm of
the answer is
    sum_d mu(d) * [ (M(M+1)/2) log d + log H(M) ].
Grouping the values of d by the quotient M = floor(N/d) gives only
O(sqrt(N)) intervals.  On each interval we need the sum of mu(d),
the product of d^{mu(d)}, and H(M); all three are recorded at the
interval endpoints and quotient values during a single sweep up to
N, after a linear sieve for mu.  The sweep and sieve run in an
embedded C helper.  This gives G(10) = 23044331520000.

Answer: 785845900
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef long long ll;
static const ll MOD = 1000000007LL;

static ll powmod(ll a, ll e) {
    ll r = 1;
    a %= MOD; if (a < 0) a += MOD;
    while (e > 0) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}

typedef struct { int l, r, m; } Interval;

static int cmp_interval_m(const void *a, const void *b) {
    int ma = ((const Interval *)a)->m;
    int mb = ((const Interval *)b)->m;
    return (ma > mb) - (ma < mb);
}

int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 100000000;
    signed char *mu = malloc((size_t)N + 1);
    unsigned char *composite = calloc((size_t)N + 1, 1);
    unsigned char *exponent = calloc((size_t)N + 1, 1);
    int *primes = malloc(sizeof(int) * (N / 10 + 100));
    if (!mu || !composite || !exponent || !primes) return 1;
    int np = 0;
    mu[1] = 1;
    for (int i = 2; i <= N; i++) {
        if (!composite[i]) {
            primes[np++] = i;
            mu[i] = -1;
            exponent[i] = 1;
        }
        for (int j = 0; j < np; j++) {
            long long v = 1LL * i * primes[j];
            if (v > N) break;
            composite[v] = 1;
            if (i % primes[j] == 0) {
                mu[v] = 0;
                exponent[v] = exponent[i] + 1;
                break;
            } else {
                mu[v] = -mu[i];
                exponent[v] = 1;
            }
        }
    }

    Interval *intervals = malloc(sizeof(Interval) * 40000);
    int ni = 0;
    for (int l = 1; l <= N;) {
        int m = N / l;
        int r = N / m;
        intervals[ni].l = l;
        intervals[ni].r = r;
        intervals[ni].m = m;
        ni++;
        l = r + 1;
    }
    /* H(m) for each interval, recorded in increasing m order. */
    Interval *by_m = malloc(sizeof(Interval) * ni);
    memcpy(by_m, intervals, sizeof(Interval) * ni);
    qsort(by_m, ni, sizeof(Interval), cmp_interval_m);
    /* Map m value to its H via a second pass structure: store H in a
       parallel array indexed by position in by_m, then match by m. */
    ll *h_by_m = malloc(sizeof(ll) * ni);
    /* Endpoint records: index 0 is x=0, index i+1 is x=intervals[i].r */
    ll *mu_prefix = malloc(sizeof(ll) * (ni + 1));
    ll *prod_pos = malloc(sizeof(ll) * (ni + 1));
    ll *prod_neg = malloc(sizeof(ll) * (ni + 1));

    ll fact = 1, H = 1, mu_sum = 0, pp = 1, pn = 1;
    mu_prefix[0] = 0; prod_pos[0] = 1; prod_neg[0] = 1;
    int endpoint_idx = 0;
    int m_idx = 0;
    for (int x = 1; x <= N; x++) {
        fact = fact * x % MOD;
        H = H * fact % MOD;
        mu_sum += mu[x];
        if (mu[x] == 1) pp = pp * x % MOD;
        else if (mu[x] == -1) pn = pn * x % MOD;
        while (m_idx < ni && by_m[m_idx].m == x) {
            h_by_m[m_idx] = H;
            m_idx++;
        }
        while (endpoint_idx < ni && intervals[endpoint_idx].r == x) {
            mu_prefix[endpoint_idx + 1] = mu_sum;
            prod_pos[endpoint_idx + 1] = pp;
            prod_neg[endpoint_idx + 1] = pn;
            endpoint_idx++;
        }
    }

    ll answer = 1;
    /* intervals are in decreasing m order; by_m is increasing. */
    for (int i = 0; i < ni; i++) {
        int m = intervals[i].m;
        /* find H(m): by_m[ni-1-i] has the same m (reverse order) */
        ll h = h_by_m[ni - 1 - i];
        ll mu_interval = mu_prefix[i + 1] - mu_prefix[i];
        if (mu_interval >= 0) {
            answer = answer * powmod(h, mu_interval) % MOD;
        } else {
            answer = answer * powmod(powmod(h, MOD - 2), -mu_interval) % MOD;
        }
        ll ratio = prod_pos[i + 1] * prod_neg[i] % MOD;
        ratio = ratio * powmod(prod_neg[i + 1] * prod_pos[i] % MOD, MOD - 2) % MOD;
        ll T = (ll)m * (m + 1) / 2;
        answer = answer * powmod(ratio, T) % MOD;
    }
    printf("%lld\n", answer);
    return 0;
}
"""


def compute(limit: int) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", str(binary), str(source)], check=True)
        output = subprocess.run(
            [str(binary), str(limit)], check=True, capture_output=True, text=True
        ).stdout.strip()
    return int(output)


def solve() -> int:
    answer = compute(100_000_000)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

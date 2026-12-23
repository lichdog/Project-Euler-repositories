"""Problem 921: Sum of p^5+q^5 over Fibonacci indices for a golden-ratio recurrence.
Approach: Writing a_n = (p_n sqrt(5)+1)/q_n, one finds q_n + p_n sqrt(5) =
(2+sqrt(5))^{5^n}.  Modulo the prime 398874989, sqrt(5) exists, so this element
splits into two components whose multiplicative orders are 99718747 and twice
that; hence each term s(F_i) is obtained from 5^{F_i} reduced modulo those
orders, with F_i reduced modulo 99718746.  The 1.6 million terms are evaluated
by an embedded C helper.
Answer: 378401935
Link: https://projecteuler.net/problem=921
"""
import os
import subprocess
import tempfile

MOD = 398874989
Q = 99718747
SQRT5 = 72648253


def _check_constants():
    assert SQRT5 * SQRT5 % MOD == 5
    # Q is prime (trial division), alpha1 has order Q, alpha2 has order 2Q.
    d = 2
    while d * d <= Q:
        assert Q % d != 0
        d += 1 if d == 2 else 2
    alpha1 = (2 + SQRT5) % MOD
    alpha2 = (2 - SQRT5) % MOD
    assert alpha1 != 1 and pow(alpha1, Q, MOD) == 1
    assert pow(alpha2, Q, MOD) == MOD - 1


C_SOURCE = r"""
#include <stdio.h>
typedef long long ll;
static const ll MOD = 398874989LL;
static const ll Q = 99718747LL;
static ll powmod(ll x, ll e, ll mod) {
    ll r = 1 % mod;
    x %= mod;
    while (e) {
        if (e & 1) r = r * x % mod;
        x = x * x % mod;
        e >>= 1;
    }
    return r;
}
int main(void) {
    const ll r = 72648253LL;
    const ll alpha1 = (2 + r) % MOD;
    const ll alpha2 = (2 - r) % MOD;
    const ll inv2 = (MOD + 1) / 2;
    const ll inv2r = powmod(2 * r % MOD, MOD - 2, MOD);
    ll total = 0;
    ll f_prev = 1, f_cur = 1; /* F_1, F_2 modulo Q-1 */
    for (ll i = 2; i <= 1618034LL; i++) {
        ll Fi;
        if (i == 2) {
            Fi = f_cur;
        } else {
            ll nxt = f_prev + f_cur;
            if (nxt >= Q - 1) nxt -= Q - 1;
            f_prev = f_cur;
            f_cur = nxt;
            Fi = f_cur;
        }
        ll e1 = powmod(5, Fi, Q);          /* 5^{F_i} modulo Q */
        ll e2 = (e1 & 1) ? e1 : e1 + Q;    /* odd lift to modulo 2Q */
        ll b1 = powmod(alpha1, e1, MOD);
        ll b2 = powmod(alpha2, e2, MOD);
        ll qv = (b1 + b2) % MOD * inv2 % MOD;
        ll p = (b1 - b2 + MOD) % MOD * inv2r % MOD;
        ll p2 = p * p % MOD, q2 = qv * qv % MOD;
        total = (total + p2 * p2 % MOD * p + q2 * q2 % MOD * qv) % MOD;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve():
    _check_constants()
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "golden.c")
        exe = os.path.join(tmp, "golden")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

"""Problem 977: Functions f on {1..n} with f^(x)(y)=f^(y)(x) for all x,y.
Approach: Putting a_i=f(i), the condition with x=1 gives a_{i+1}=a_{a_i},
and this condition is also sufficient. The orbit v_0=1,v_1=a_1,... has
preperiod mu and period lambda; writing the cycle as c_0..c_{lambda-1},
the orbit equation forces c_j = mu+j+1 (mod lambda), forces the tail to
be 1,2,...,mu-1 followed by one extra value x=mu (mod lambda) when
mu>=2, and leaves the cycle entries otherwise free in their residue
classes. Counting residue-class choices for mu=0, mu=1 and mu>=2 gives a
double sum over lambda and t=n-mu; for fixed lambda the inner sum over
t is grouped by q=floor((t+1)/lambda), where the sum over the remainder
is a geometric series, and evaluated modulo 10^9+7 in an embedded C
helper (about n log n blocks).
Answer: 537945304
Link: https://projecteuler.net/problem=977
"""
import os
import subprocess
import tempfile

MOD = 10 ** 9 + 7

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
static const long long MOD = 1000000007LL;
static long long powmod(long long a, long long e) {
    long long r = 1;
    a %= MOD;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
int main(int argc, char **argv) {
    long long n = atoll(argv[1]);
    long long total = 0;
    for (long long lam = 1; lam <= n; lam++) {
        /* mu = 0 */
        long long q = n / lam, rem = n % lam;
        long long e = rem > 0 ? rem - 1 : 0;
        total = (total + powmod(q + 1, e) * powmod(q, lam - 1 - e)) % MOD;
        /* mu = 1 */
        if (lam <= n - 1) {
            q = (n - 1) / lam; rem = (n - 1) % lam;
            total = (total + powmod(q + 1, rem) * powmod(q, lam - rem)) % MOD;
        }
        /* mu >= 2: u=t+1 in [lam+1, n-1], q=floor(u/lam) */
        if (lam + 1 > n - 1) continue;
        long long Q = (n - 1) / lam;
        long long R = (n - 1) % lam;
        long long qpow = powmod(1, lam); /* q^lam for current q, starts q=1 */
        for (long long qq = 1; qq < Q; qq++) {
            long long nextpow = powmod(qq + 1, lam);
            long long block = (qq * qq % MOD) * ((nextpow - qpow + MOD) % MOD) % MOD;
            block = (block - qpow + MOD) % MOD;
            total += block;
            if (total >= (1LL << 62)) total %= MOD;
            qpow = nextpow;
        }
        total %= MOD;
        /* last block q=Q, rem=0..R (qpow is Q^lam here if Q>=1) */
        if (Q >= 1) {
            if (Q == 1) qpow = 1;
            long long partial;
            if (R == lam - 1) {
                long long nextpow = powmod(Q + 1, lam);
                partial = (Q * Q % MOD) * ((nextpow - qpow + MOD) % MOD) % MOD;
                partial = (partial - qpow + MOD) % MOD;
            } else {
                long long s = powmod(qpow == 0 ? 0 : Q, lam - R) *
                    ((powmod(Q + 1, R + 1) - powmod(Q, R + 1) + MOD) % MOD) % MOD;
                partial = (Q % MOD) * s % MOD;
                partial = (partial - qpow + MOD) % MOD;
            }
            total = (total + partial) % MOD;
        }
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def count_exact(n):
    """Direct double-sum formula, exact; used for the given examples."""
    total = 0
    for lam in range(1, n + 1):
        q, rem = divmod(n, lam)
        e = max(rem - 1, 0)
        total += (q + 1) ** e * q ** (lam - 1 - e)
        if lam <= n - 1:
            q, rem = divmod(n - 1, lam)
            total += (q + 1) ** rem * q ** (lam - rem)
        for t in range(lam, n - 1):
            q, rem = divmod(t + 1, lam)
            total += (t // lam) * (q + 1) ** rem * q ** (lam - rem)
    return total


def count_mod(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


def solve():
    assert count_exact(3) == 8
    assert count_exact(7) == 174
    assert count_exact(100) == 570271270297640131
    assert count_mod(100) == 570271270297640131 % MOD
    return count_mod(10 ** 6)


if __name__ == "__main__":
    print(solve())

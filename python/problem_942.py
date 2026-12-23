"""Problem 942: Minimal square root of q=74207281 modulo the Mersenne prime 2^q-1.
Approach: Let s=2^((q+1)/2) mod p, a primitive q-th root of unity.  The Gauss sum
sum_e (e/q) s^e squares to q in F_p (q = 1 mod 4), and s^e=2^t with e=2t mod q, so
it equals S=sum_t (2t mod q / q) 2^t as an ordinary signed integer.  The top two
coefficients of S are both +1 (q = 1 mod 8), hence S>2^(q-1) and the smaller root
is R=p-S.  Quadratic residues mod q are sieved in C to evaluate S mod 1e9+7.
Answer: 557539756
Link: https://projecteuler.net/problem=942
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    long long q = 74207281LL, MOD = 1000000007LL;
    unsigned char *res = calloc(q, 1);
    for (long long i = 1; i <= (q - 1) / 2; i++) res[(i * i) % q] = 1;
    long long S = 0, pow2 = 2, e = 2;
    for (long long t = 1; t < q; t++) {
        if (res[e]) { S += pow2; if (S >= MOD) S -= MOD; }
        else { S -= pow2; if (S < 0) S += MOD; }
        pow2 = pow2 * 2 % MOD;
        e += 2; if (e >= q) e -= q;
    }
    long long pmod = 1, base = 2, exp = q;
    while (exp) {
        if (exp & 1) pmod = pmod * base % MOD;
        base = base * base % MOD; exp >>= 1;
    }
    long long ans = (pmod - 1 - S) % MOD;
    if (ans < 0) ans += MOD;
    printf("%lld\n", ans);
    return 0;
}
"""


def _small_root(q):
    """Same Gauss-sum formula for tiny q, for checking the examples."""
    p = 2**q - 1
    S = sum(
        (1 if pow((2 * t) % q, (q - 1) // 2, q) == 1 else -1) * (1 << t)
        for t in range(1, q)
    )
    r = S % p
    return min(r, p - r)


def solve():
    assert _small_root(5) == 6
    assert _small_root(17) == 47569
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

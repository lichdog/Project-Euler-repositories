"""Counting Feynman diagrams.

https://projecteuler.net/problem=781

Approach: label the n degree-3 vertices and add a special element s for
the two degree-1 vertices.  The blue edges form a permutation pi of the
n+1 elements with pi(i) != i for every vertex i (s may be fixed), and the
red edges form a perfect matching.  Exponential generating functions in
y = x^2 (n = 2m) give A(y) = C(y) B(y), where A counts all structures,
B counts vacuum-only structures (derangement plus matching), and C counts
connected diagrams containing s, so F(2m) is the coefficient of y^m in
C = A / B.  With e_n = sum_{k<=n} (-1)^k/k!,
    A_m = ((2m+1) e_{2m} + e_{2m-1}) (2m-1)!!,
    B_m = e_{2m} (2m-1)!!.
The series division to m = 25000 is O(m^2) and is done by a small
embedded C helper.

Answer: 162450870
"""

import subprocess
import tempfile
import os

MOD = 1_000_000_007

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int m = atoi(argv[1]);
    long long *A = malloc((m + 1) * sizeof(long long));
    long long *B = malloc((m + 1) * sizeof(long long));
    long long *C = malloc((m + 1) * sizeof(long long));
    for (int i = 0; i <= m; i++) if (scanf("%lld", &A[i]) != 1) return 1;
    for (int i = 0; i <= m; i++) if (scanf("%lld", &B[i]) != 1) return 1;
    const long long MOD = 1000000007LL;
    for (int i = 0; i <= m; i++) {
        __int128 acc = A[i];
        for (int j = 1; j <= i; j++) {
            acc -= (__int128)B[j] * C[i - j];
            if ((j & 1023) == 0) acc %= MOD;
        }
        long long v = (long long)(acc % MOD);
        if (v < 0) v += MOD;
        C[i] = v;
    }
    printf("%lld\n", C[m]);
    return 0;
}
"""


def series_AB(m: int):
    """Return lists A[0..m], B[0..m] modulo MOD."""
    n = 2 * m
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    e = [0] * (n + 1)
    acc = 0
    for i in range(n + 1):
        acc = (acc + (inv_fact[i] if i % 2 == 0 else -inv_fact[i])) % MOD
        e[i] = acc
    A = [0] * (m + 1)
    B = [0] * (m + 1)
    double_fact = 1  # (2i-1)!!
    for i in range(m + 1):
        if i:
            double_fact = double_fact * (2 * i - 1) % MOD
        B[i] = e[2 * i] * double_fact % MOD
        p = ((2 * i + 1) * e[2 * i] + (e[2 * i - 1] if i else 0)) % MOD
        A[i] = p * double_fact % MOD
    return A, B


def F(n: int) -> int:
    assert n % 2 == 0
    m = n // 2
    A, B = series_AB(m)
    if m <= 2000:
        C = [0] * (m + 1)
        for i in range(m + 1):
            C[i] = (A[i] - sum(B[j] * C[i - j] for j in range(1, i + 1))) % MOD
        return C[m]
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "div.c")
        exe = os.path.join(td, "div")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        data = " ".join(map(str, A + B))
        out = subprocess.run(
            [exe, str(m)], input=data, capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = F(50000)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Problem 628: Open chess positions on a 10^8 x 10^8 board.
https://projecteuler.net/problem=628
Approach: Track the rightmost reachable column R in each row for a rook
moving only right/up past the permutation of pawns.  R jumps to the far
right as soon as a pawn lies strictly left of the current frontier, and
otherwise drops by one exactly on a descending consecutive run.  Hence a
position is blocked precisely when the permutation starts with a descending
run down to 0 (the rook is trapped), or when the suffix after the largest
pawn is a descending consecutive run.  Counting those two families gives
f(n) = n! - 2(n-1)! + (n-2) + sum_{j=1}^{n-2} (n-j-3) j!, evaluated modulo
1008691207 by a compiled loop over the factorials.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    long long n = atoll(argv[1]);
    const long long MOD = 1008691207LL;
    if (n < 3) { printf("0\n"); return 0; }
    long long fact = 1;          /* j! */
    long long sum = 0;
    long long fact_nm1 = 1, fact_n = 1;
    for (long long j = 1; j <= n; j++) {
        fact = fact * (j % MOD) % MOD;
        if (j <= n - 2) {
            long long coeff = (n - j - 3) % MOD;
            sum = (sum + coeff * fact) % MOD;
        }
        if (j == n - 1) fact_nm1 = fact;
        if (j == n) fact_n = fact;
    }
    long long ans = (fact_n - 2 * fact_nm1 + (n - 2) + sum) % MOD;
    if (ans < 0) ans += MOD;
    printf("%lld\n", ans);
    return 0;
}
"""


def f(n):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe, str(n)], capture_output=True, text=True, check=True)
    return int(out.stdout.strip())


def solve():
    return f(10**8)


if __name__ == "__main__":
    print(solve())

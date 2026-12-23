"""Problem 648: Skipping squares, F(1000) modulo 10^9.
https://projecteuler.net/problem=648
Approach: Let b_m = 1 + (expected future skipped squares just after m^2),
as a power series in rho.  Summing the geometric chances of reaching the
next square gives b_m = 1 + c_m b_{m+1} with
c_m = (1-rho) - (1-rho)^2 + ... - (1-rho)^(2m), a polynomial with a factor
rho.  Also F(n) is the coefficient of rho^n in b_1.  Since each step
gains a factor rho, truncating at degree 1000 and running the recurrence
backwards from b_1001 = 1 (constant term only) determines that
coefficient; the convolutions and the updates
c_{m-1} = c_m - rho (1-rho)^(2m-1) run in a compiled helper modulo 10^9,
using a Pascal triangle for the binomial coefficients.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const long long MOD = 1000000000LL;
int main(int argc, char **argv) {
    int N = atoi(argv[1]);          /* target degree */
    int PMAX = 2 * N + 2;
    /* Pascal triangle C[n][k] mod MOD for k <= N. */
    int *binom = calloc((size_t)(PMAX + 1) * (N + 1), sizeof(int));
    #define BINOM(n, k) binom[(size_t)(n) * (N + 1) + (k)]
    for (int n = 0; n <= PMAX; n++) {
        BINOM(n, 0) = 1;
        int kmax = n < N ? n : N;
        for (int k = 1; k <= kmax; k++) {
            long long v = (long long)BINOM(n - 1, k - 1) + BINOM(n - 1, k);
            BINOM(n, k) = (int)(v >= MOD ? v - MOD : v);
        }
    }
    /* c = c_N coefficients: sum_{j=1}^{2N} (-1)^(j+1) (1-rho)^j. */
    long long *c = calloc(N + 1, sizeof(long long));
    for (int j = 1; j <= 2 * N; j++) {
        int kmax = j < N ? j : N;
        for (int d = 0; d <= kmax; d++) {
            long long term = BINOM(j, d);
            /* sign (-1)^(j+1) * (-1)^d */
            if ((j + 1 + d) & 1) c[d] -= term; else c[d] += term;
        }
    }
    for (int d = 0; d <= N; d++) {
        c[d] %= MOD;
        if (c[d] < 0) c[d] += MOD;
    }
    long long *b_old = calloc(N + 1, sizeof(long long));
    long long *b_new = calloc(N + 1, sizeof(long long));
    b_old[0] = 1;                   /* b_{N+1}, constant term only */
    for (int m = N; m >= 1; m--) {
        int D = N + 1 - m;          /* degree needed for b_m */
        b_new[0] = 1;
        for (int d = 1; d <= D; d++) {
            unsigned long long acc = 0;
            int since = 0;
            for (int j = 1; j <= d; j++) {
                acc += (unsigned long long)c[j] * (unsigned long long)b_old[d - j];
                if (++since == 8) { acc %= (unsigned long long)MOD; since = 0; }
            }
            b_new[d] = (long long)(acc % (unsigned long long)MOD);
        }
        /* swap b_old and b_new */
        long long *tmp = b_old; b_old = b_new; b_new = tmp;
        if (m > 1) {
            /* c_{m-1} = c_m - rho (1-rho)^(2m-1) */
            int e = 2 * m - 1;
            for (int d = 1; d <= N; d++) {
                if (d - 1 > e) break;
                long long term = BINOM(e, d - 1);
                /* subtract (-1)^(d-1) * term */
                if ((d - 1) & 1) c[d] += term; else c[d] -= term;
                c[d] %= MOD;
                if (c[d] < 0) c[d] += MOD;
            }
        }
    }
    printf("%lld\n", b_old[N]);
    return 0;
}
"""


def f_value(n):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run(
            [exe, str(n)], capture_output=True, text=True, check=True
        )
    return int(out.stdout.strip())


def solve():
    return f_value(1000)


if __name__ == "__main__":
    print(solve())

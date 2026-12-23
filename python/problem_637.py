"""Problem 637: Flexible digit sum, g(10^7, 10, 3).
https://projecteuler.net/problem=637
Approach: For i >= B, f(i, B) = 1 iff the digit sum s_B(i) <= B-1, and
f(i, B) = 2 iff some grouping of the base-B digits has sum S with
s_B(S) <= B-1 (otherwise f = 3 in this range, since grouping all digits
separately gives S = s_B(i), whose own f-value is at most 2).  The
all-singletons grouping already works unless s_B(s_B(i)) > B-1; for those
i a compiled helper searches grouping sums up to a cap by bitset DP and,
if that fails, enumerates all groupings exactly.  This classifies every
i <= 10^7 in bases 10 and 3 and sums those with equal f-values.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int digits_of(int n, int b, int *d) {
    int len = 0, tmp[20];
    while (n) { tmp[len++] = n % b; n /= b; }
    for (int i = 0; i < len; i++) d[i] = tmp[len - 1 - i];
    return len;
}
static int dsum_val(int n, int b) {
    int s = 0;
    while (n) { s += n % b; n /= b; }
    return s;
}
/* Is there a grouping sum <= cap whose digit sum is <= b-1? */
static int capped_exists(int *d, int len, int b, int cap) {
    int W = (cap + 64) / 64;
    uint64_t reach[20][8];
    memset(reach, 0, sizeof(reach));
    reach[0][0] = 1;
    for (int pos = 0; pos < len; pos++) {
        int val = 0;
        for (int L = 1; pos + L <= len; L++) {
            val = val * b + d[pos + L - 1];
            if (val > cap) break;
            int ws = val / 64, bs = val % 64;
            for (int w = W - 1; w >= 0; w--) {
                uint64_t bits = 0;
                if (w - ws >= 0) {
                    bits = reach[pos][w - ws] << bs;
                    if (bs && w - ws - 1 >= 0)
                        bits |= reach[pos][w - ws - 1] >> (64 - bs);
                }
                reach[pos + L][w] |= bits;
            }
        }
    }
    for (int s = 0; s <= cap; s++)
        if ((reach[len][s / 64] >> (s % 64)) & 1ULL)
            if (dsum_val(s, b) <= b - 1) return 1;
    return 0;
}
static int exact_exists_rec(int *d, int len, int b, int pos, int sum) {
    if (pos == len) return dsum_val(sum, b) <= b - 1;
    int val = 0;
    for (int L = 1; pos + L <= len; L++) {
        val = val * b + d[pos + L - 1];
        if (exact_exists_rec(d, len, b, pos + L, sum + val)) return 1;
    }
    return 0;
}
static int f_value(int i, int b, int cap) {
    if (i < b) return 0;
    int d[20];
    int len = digits_of(i, b, d);
    int s = 0;
    for (int j = 0; j < len; j++) s += d[j];
    if (s <= b - 1) return 1;
    if (dsum_val(s, b) <= b - 1) return 2;
    if (capped_exists(d, len, b, cap)) return 2;
    return exact_exists_rec(d, len, b, 0, 0) ? 2 : 3;
}
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    long long eqsum = 0;
    #pragma omp parallel for reduction(+:eqsum) schedule(static)
    for (int i = 1; i <= N; i++) {
        if (f_value(i, 10, 200) == f_value(i, 3, 243)) eqsum += i;
    }
    printf("%lld\n", eqsum);
    return 0;
}
"""


def g_value(n):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(
            ["gcc", "-O2", "-fopenmp", "-o", exe, src], check=True
        )
        out = subprocess.run(
            [exe, str(n)], capture_output=True, text=True, check=True
        )
    return int(out.stdout.strip())


def solve():
    return g_value(10**7)


if __name__ == "__main__":
    print(solve())

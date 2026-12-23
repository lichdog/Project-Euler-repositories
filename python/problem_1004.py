"""Problem 1004: Balanced Integer.

A positive integer is balanced when, for its decimal digit word w,
the length I(w) of the longest non-decreasing subsequence equals the
length D(w) of the longest strictly decreasing subsequence.  Count all
balanced positive integers modulo 1_000_000_007.  (There are only
finitely many: D(w) <= 10 since a strictly decreasing subsequence uses
distinct digits, and balanced means I(w) = D(w), while the
Erdos-Szekeres / Schensted bound gives |w| <= I(w) D(w) <= 100.)

Own solution via the Robinson-Schensted-Knuth correspondence.  A word
over the digits 0..9 maps bijectively to a pair (P, Q) of tableaux of
the same shape lambda, where P is semistandard with entries in 0..9
and Q is standard.  Schensted's theorem says lambda_1 = I(w) and the
number of rows of lambda is D(w).  Hence balanced words (allowing a
leading zero) are counted by summing, over shapes with
lambda_1 = number of rows = k <= 10, the product

    (# semistandard tableaux of shape lambda with entries 0..9)
    x (# standard tableaux of shape lambda)
  = [prod over cells (10 + j - i) / hook(cell)]   (hook-content)
    x [|lambda|! / prod over cells hook(cell)]    (hook-length)

with cells indexed from (0, 0).  From this we subtract the empty word
and the balanced words with a leading zero.  For a leading-zero word
0u with u nonempty, I(0u) = I(u) + 1 (the 0 can precede any
non-decreasing subsequence) and D(0u) = D(u) (a strictly decreasing
subsequence starting at 0 has length 1), so 0u is balanced iff
D(u) = I(u) + 1, i.e. u has RSK shape with rows = lambda_1 + 1.
The word "0" itself is one further leading-zero balanced word.

The shape sum is evaluated modulo 1_000_000_007 by the embedded C
program (all hook lengths are <= 19, hence invertible modulo the
prime).  Verified against the statement: 77429 is balanced
(I = D = 3), and the length-restricted count (at most 4 digits)
reproduces the given 2274 balanced integers below 10^4, also checked
by direct brute force in this script.
Answer: 452448508
Link: https://projecteuler.net/problem=1004
"""

import subprocess
import tempfile
from pathlib import Path

MOD = 1_000_000_007

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static ll fact_[101];
static ll inv2_[25];
static int lam[10];
static int max_len; /* -1 = unrestricted */
static ll total_eq, total_lead;

static ll weight(int rows) {
    int n = 0, cols = rows ? lam[0] : 0;
    int conj[10] = {0};
    for (int i = 0; i < rows; i++) {
        n += lam[i];
        for (int j = 0; j < lam[i]; j++) conj[j]++;
    }
    if (max_len >= 0 && n > max_len) return 0;
    ll w = fact_[n];
    for (int i = 0; i < rows; i++)
        for (int j = 0; j < lam[i]; j++) {
            int hook = lam[i] - j + conj[j] - i - 1;
            w = w * (10 + j - i) % MOD * inv2_[hook] % MOD;
        }
    (void)cols;
    return w;
}

/* partitions with exactly `rows` parts, first part = cols,
   non-increasing, each >= 1; add weight to *acc */
static void gen(int rows, int cols, int pos, int maxv, ll *acc) {
    if (pos == rows) {
        *acc = (*acc + weight(rows)) % MOD;
        return;
    }
    for (int v = maxv; v >= 1; v--) {
        if (pos == 0 && v != cols) continue;
        lam[pos] = v;
        gen(rows, cols, pos + 1, v, acc);
    }
}

int main(int argc, char **argv) {
    max_len = argc > 1 ? atoi(argv[1]) : -1;
    fact_[0] = 1;
    for (int i = 1; i <= 100; i++) fact_[i] = fact_[i - 1] * i % MOD;
    for (int i = 1; i < 25; i++) {
        ll inv = 1, base = i, e = MOD - 2;
        while (e) {
            if (e & 1) inv = inv * base % MOD;
            base = base * base % MOD;
            e >>= 1;
        }
        inv2_[i] = inv * inv % MOD;
    }
    /* balanced words incl. empty and leading zeros */
    for (int k = 0; k <= 10; k++) {
        if (k == 0) { total_eq = (total_eq + 1) % MOD; continue; }
        gen(k, k, 0, k, &total_eq);
    }
    /* leading-zero balanced words: "0" plus 0u with D(u)=I(u)+1.
       For the length-restricted count the caller passes max_len = L-1
       for this part via a second run; here max_len applies to u. */
    total_lead = 1;
    for (int c = 0; c <= 9; c++) gen(c + 1, c, 0, c, &total_lead);
    printf("%lld %lld\n", total_eq, total_lead);
    return 0;
}
"""


def _run_c(max_len_eq, max_len_u):
    """Return (eq, lead) with |lambda| <= max_len_eq for the balanced
    sum and |mu| <= max_len_u for the leading-zero sum (-1 = no cap).
    The C program applies one cap to both, so run it twice and take
    the relevant component from each run."""
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "p1004.c"
        exe = Path(td) / "p1004"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        eq = int(subprocess.check_output([str(exe), str(max_len_eq)]).split()[0])
        lead = int(subprocess.check_output([str(exe), str(max_len_u)]).split()[1])
    return eq, lead


def _balanced_bruteforce(limit):
    def lengths(w):
        best_i = [1] * len(w)
        best_d = [1] * len(w)
        for i in range(len(w)):
            for j in range(i):
                if w[j] <= w[i]:
                    best_i[i] = max(best_i[i], best_i[j] + 1)
                if w[j] > w[i]:
                    best_d[i] = max(best_d[i], best_d[j] + 1)
        return max(best_i), max(best_d)

    assert lengths([7, 7, 4, 2, 9]) == (3, 3)  # 77429 from the statement
    return sum(
        1
        for n in range(1, limit)
        if lengths([int(c) for c in str(n)])[0]
        == lengths([int(c) for c in str(n)])[1]
    )


def solve():
    # Statement checkpoint: 2274 balanced integers below 10^4.
    assert _balanced_bruteforce(10_000) == 2274
    eq4, lead4 = _run_c(4, 3)
    assert (eq4 - 1 - lead4) % MOD == 2274
    eq, lead = _run_c(-1, -1)
    return (eq - 1 - lead) % MOD


if __name__ == "__main__":
    print(solve())

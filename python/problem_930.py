"""Problem 930: Sum of expected gathering times for balls on a cycle of bowls.
Approach: Fourier expansion of the hitting-time equation on the labelled-ball
state space gives F(n,m) as a sum over frequency vectors k in Z_n^m with
coordinate sum 0 (excluding k=0) of 1/(1 - (1/m) sum_j cos(2 pi k_j/n)).
Grouping frequency vectors by the counts of each residue turns this into a
sum over compositions of m into n parts weighted by multinomial coefficients,
evaluated in long double by an embedded C helper.
Answer: 1.345679959251e12
Link: https://projecteuler.net/problem=930
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <math.h>
static int n, m;
static long double cosv[16];
static long double fact[16];
static long double total;
static void rec(int t, int remaining, int sum_mod, long double lam_sum, long double den) {
    if (t == n - 1) {
        int c = remaining;
        if ((sum_mod + t * c) % n != 0) return;
        long double lam = (lam_sum + c * cosv[t]) / m;
        if (lam > 1.0L - 1e-18L) return; /* the all-zero frequency vector */
        long double mult = fact[m] / (den * fact[c]);
        total += mult / (1.0L - lam);
        return;
    }
    for (int c = 0; c <= remaining; c++) {
        rec(t + 1, remaining - c, (sum_mod + t * c) % n,
            lam_sum + c * cosv[t], den * fact[c]);
    }
}
int main(void) {
    fact[0] = 1;
    for (int i = 1; i < 16; i++) fact[i] = fact[i - 1] * i;
    long double grand = 0;
    for (n = 2; n <= 12; n++) {
        for (int t = 0; t < n; t++)
            cosv[t] = cosl(2.0L * acosl(-1.0L) * t / n);
        for (m = 2; m <= 12; m++) {
            total = 0;
            rec(0, m, 0, 0.0L, 1.0L);
            grand += total;
        }
    }
    printf("%.12Le\n", grand);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "gathering.c")
        exe = os.path.join(tmp, "gathering")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return out.stdout.strip().replace("e+", "e")


if __name__ == "__main__":
    print(solve())

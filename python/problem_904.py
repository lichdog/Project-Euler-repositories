"""Problem 904: Sum over cube-root angles of perimeters of integer right triangles whose median angle is closest to the target, hypotenuse at most 10^10.
Approach: The median angle theta satisfies tan(theta)=3ab/(2c^2), so for a target angle the leg ratio is determined; with Euclid parameters p/q this becomes approximating two explicit real numbers by fractions p/q with p^2+q^2 bounded. Continued-fraction semiconvergents give the nearest fractions on each side, each candidate is scaled to the hypotenuse limit, and the best is chosen by angle difference then area. The candidate search is implemented in embedded C and was validated against brute force for hypotenuse at most 10^6 for all 45000 angles.
Answer: 880652522278760
Link: https://projecteuler.net/problem=904
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long i64;
typedef __int128 i128;
static i64 igcd(i64 a, i64 b) { return b ? igcd(b, a % b) : a; }
static long double best_diff;
static long double best_area;
static i64 best_per;
static long double alpha_deg;
static i64 Lglob;
static void evaluate(i64 p, i64 q) {
    if (q < 1 || p <= q) return;
    i128 pp = (i128)p * p, qq = (i128)q * q;
    if (pp + qq > (i128)2 * Lglob) return;
    i64 a = (i64)(pp - qq);
    i64 b = 2 * p * q;
    i64 c = (i64)(pp + qq);
    i64 g = igcd(a, igcd(b, c));
    a /= g; b /= g; c /= g;
    if (c > Lglob || c <= 0) return;
    i64 k = Lglob / c;
    long double theta = atan2l(3.0L * (long double)a * (long double)b,
                               2.0L * ((long double)a * a + (long double)b * b))
                        * 180.0L / acosl(-1.0L);
    long double diff = fabsl(theta - alpha_deg);
    long double area = (long double)k * k * (long double)a * b / 2.0L;
    if (diff < best_diff - 1e-18L ||
        (fabsl(diff - best_diff) <= 1e-18L && area > best_area)) {
        best_diff = diff;
        best_area = area;
        best_per = k * (a + b + c);
    }
}
static void candidates(long double t) {
    /* continued fraction semiconvergents of t */
    i64 p_prev2 = 0, p_prev1 = 1, q_prev2 = 1, q_prev1 = 0;
    long double x = t;
    for (int iter = 0; iter < 200; iter++) {
        if (!(x > 0) || x > 1e18L) break;
        i64 term = (i64)floorl(x);
        if (term < 0) break;
        /* largest k <= term with p^2+q^2 <= 2L */
        i64 hi = term > 400000 ? 400000 : term;
        i64 lo = 0;
        while (lo < hi) {
            i64 mid = lo + (hi - lo + 1) / 2;
            i128 p = (i128)mid * p_prev1 + p_prev2;
            i128 q = (i128)mid * q_prev1 + q_prev2;
            if (p * p + q * q <= (i128)2 * Lglob) lo = mid;
            else hi = mid - 1;
        }
        for (i64 k = lo - 2; k <= lo + 2; k++) {
            if (k < 1 || k > term) continue;
            i128 p = (i128)k * p_prev1 + p_prev2;
            i128 q = (i128)k * q_prev1 + q_prev2;
            if (p > 400000 || q > 400000) continue;
            evaluate((i64)p, (i64)q);
            evaluate((i64)p + 1, (i64)q);
            evaluate((i64)p - 1, (i64)q);
            evaluate((i64)p, (i64)q + 1);
            evaluate((i64)p, (i64)q - 1);
        }
        i128 p_new = (i128)term * p_prev1 + p_prev2;
        i128 q_new = (i128)term * q_prev1 + q_prev2;
        if (p_new > 400000 || q_new > 400000) break;
        p_prev2 = p_prev1; p_prev1 = (i64)p_new;
        q_prev2 = q_prev1; q_prev1 = (i64)q_new;
        long double frac = x - (long double)term;
        if (frac < 1e-18L) break;
        x = 1.0L / frac;
    }
}
static i64 f_angle(long double alpha, i64 L) {
    alpha_deg = alpha;
    Lglob = L;
    best_diff = 1e100L;
    best_area = -1;
    best_per = 0;
    long double rad = alpha * acosl(-1.0L) / 180.0L;
    long double z = 3.0L / (2.0L * tanl(rad));
    long double s = (z + sqrtl(z * z - 4.0L)) / 2.0L;
    for (int branch = 0; branch < 2; branch++) {
        long double ss = branch == 0 ? s : 1.0L / s;
        long double t = ss + sqrtl(ss * ss + 1.0L);
        candidates(t);
    }
    return best_per;
}
int main(int argc, char **argv) {
    if (argc >= 4 && strcmp(argv[1], "f") == 0) {
        long double alpha = strtold(argv[2], NULL);
        i64 L = strtoll(argv[3], NULL, 10);
        printf("%lld\n", (long long)f_angle(alpha, L));
        return 0;
    }
    int N = argc > 1 ? atoi(argv[1]) : 45000;
    i64 L = argc > 2 ? strtoll(argv[2], NULL, 10) : 10000000000LL;
    i64 total = 0;
    for (int n = 1; n <= N; n++) {
        long double alpha = cbrtl((long double)n);
        total += f_angle(alpha, L);
    }
    printf("%lld\n", (long long)total);
    return 0;
}
"""


def _run(args):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "p904.c")
        exe = os.path.join(td, "p904")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run([exe] + args, check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


def solve():
    return _run(["45000", "10000000000"])


if __name__ == "__main__":
    print(solve())

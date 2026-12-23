"""Problem 643: 2-friendly pairs up to 10^11.
https://projecteuler.net/problem=643
Approach: Count ordered pairs of even numbers whose odd parts are coprime,
then subtract the diagonal (powers of two) and halve.  Mobius inversion
over the odd common divisor d gives sum_d mu(d) S(d)^2, where
S(d) = sum_{a>=1} #{odd t <= n/(d 2^a)}.  Small d are summed directly
after a mu sieve; for large d, S(d) takes few values, so d is grouped into
intervals of constant S(d) and the mu sums over intervals come from the
summatory function of mu over odd arguments, computed for all values
floor(n/i) by a Du Jiao sieve using sum_{d odd} mu(d) floor(x/d) =
floor(log2 x) + 1.  All of this runs in a compiled helper.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static const long long MOD = 1000000007LL;
static long long N;
static long long S_of_d(long long d) {
    long long total = 0;
    for (long long denom = 2 * d; denom <= N; ) {
        long long x = N / denom;
        total += (x + 1) / 2;   /* odd t <= x */
        if (denom > N / 2) break;
        denom *= 2;
    }
    return total;
}
int main(int argc, char **argv) {
    N = atoll(argv[1]);
    const int D0 = 5000000;
    /* Linear sieve for mu up to D0, and prefix sums over odd arguments. */
    signed char *mu = malloc(D0 + 1);
    int *primes = malloc(sizeof(int) * 400000);
    unsigned char *comp = calloc(D0 + 1, 1);
    int pi = 0;
    mu[1] = 1;
    for (int i = 2; i <= D0; i++) {
        if (!comp[i]) { primes[pi++] = i; mu[i] = -1; }
        for (int j = 0; j < pi; j++) {
            long long v = 1LL * i * primes[j];
            if (v > D0) break;
            comp[v] = 1;
            if (i % primes[j] == 0) { mu[v] = 0; break; }
            mu[v] = -mu[i];
        }
    }
    /* Du Jiao values for M_odd at all floor(N/i). */
    long long sq = sqrtl((long double)N);
    while ((sq + 1) * (sq + 1) <= N) sq++;
    while (sq * sq > N) sq--;
    /* values array: distinct floor(N/i), ascending */
    int cap = 2 * (int)sq + 10;
    long long *vals = malloc(sizeof(long long) * cap);
    int nv = 0;
    for (long long l = 1; l <= N; ) {
        long long q = N / l;
        vals[nv++] = q;
        l = N / q + 1;
    }
    /* vals currently descending; reverse */
    for (int i = 0, j = nv - 1; i < j; i++, j--) {
        long long tmp = vals[i]; vals[i] = vals[j]; vals[j] = tmp;
    }
    long long *M = malloc(sizeof(long long) * nv);
    /* prefix M_odd for small arguments from mu sieve */
    int *pref_odd = malloc(sizeof(int) * (D0 + 1));
    pref_odd[0] = 0;
    for (int i = 1; i <= D0; i++)
        pref_odd[i] = pref_odd[i - 1] + ((i & 1) ? mu[i] : 0);
    /* index lookup: v <= sq -> position of v in vals (vals[0]=1,...);
       v > sq -> position nv - N/v ... standard mapping, verified by search
       fallback through binary search for safety in the grouping loop. */
    for (int idx = 0; idx < nv; idx++) {
        long long v = vals[idx];
        if (v <= D0) { M[idx] = pref_odd[v]; continue; }
        long long lv = 0;
        while ((1LL << (lv + 1)) <= v) lv++;
        long long ans = lv + 1;   /* floor(log2 v) + 1 */
        for (long long l = 2; l <= v; ) {
            long long q = v / l;
            long long r = v / q;
            /* M_odd(q): q < v, already computed; locate q in vals */
            long long mq;
            if (q <= D0) mq = pref_odd[q];
            else {
                /* q = floor(N/t) for some t; O(1) index into vals */
                long long idxq = (q <= sq) ? (q - 1) : (nv - N / q);
                mq = M[idxq];
            }
            ans -= (r - l + 1) * mq;
            l = r + 1;
        }
        M[idx] = ans;
    }
    /* helper lambda via function-like macro for M_odd(x), x = floor(N/t) form */
    long long ordered = 0;
    /* small odd d */
    for (int d = 1; d <= D0 && d <= N / 2; d += 2) {
        if (!mu[d]) continue;
        long long s = S_of_d(d) % MOD;
        ordered = (ordered + (long long)mu[d] * s % MOD * s) % MOD;
    }
    /* large odd d grouped by constant S(d) */
    long long d = D0 + 1;
    if ((d & 1) == 0) d++;
    long long dmax = N / 2;
    long long prev_M = pref_odd[D0 < dmax ? D0 : (int)dmax];
    while (d <= dmax) {
        long long s = S_of_d(d);
        if (s == 0) break;
        /* maximal r >= d with S_of_d(r) == s, by binary search */
        long long lo = d, hi = dmax;
        while (lo < hi) {
            long long mid = lo + (hi - lo + 1) / 2;
            if (S_of_d(mid) >= s) lo = mid; else hi = mid - 1;
        }
        long long r = lo;
        /* sum of mu over odd arguments in [d, r] = M_odd(r) - M_odd(d-1).
           Both endpoints are of the form floor(N/t) (or handled by sieve),
           except d-1 which is the previous interval end. */
        long long Mr, Md;
        if (r <= D0) Mr = pref_odd[r];
        else {
            long long idxr = (r <= sq) ? (r - 1) : (nv - N / r);
            if (vals[idxr] != r) { fprintf(stderr, "endpoint not in vals: %lld\n", r); return 1; }
            Mr = M[idxr];
        }
        Md = prev_M;
        long long mu_sum = Mr - Md;
        long long sm = s % MOD;
        ordered = (ordered + (mu_sum % MOD) * sm % MOD * sm) % MOD;
        prev_M = Mr;
        d = r + 1;
        if ((d & 1) == 0) d++;
    }
    /* subtract diagonal: even powers of two */
    long long diag = 0;
    for (long long p = 2; p <= N; p *= 2) diag++;
    long long ans = (ordered - diag) % MOD;
    if (ans < 0) ans += MOD;
    ans = ans * ((MOD + 1) / 2) % MOD;   /* inverse of 2 */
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
        subprocess.run(["gcc", "-O2", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run(
            [exe, str(n)], capture_output=True, text=True, check=True
        )
    return int(out.stdout.strip())


def solve():
    return f(10**11)


if __name__ == "__main__":
    print(solve())

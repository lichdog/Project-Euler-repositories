"""Problem 642: Sum of largest prime factors up to 201820182018.
https://projecteuler.net/problem=642
Approach: Group integers by their largest prime factor p; the cofactor
must be p-smooth, so F(N) = sum_p p * psi(N/p, p).  Three ranges are
handled in a compiled helper.  For p > sqrt(N) the smooth count is
floor(N/p), and grouping by that quotient needs prime sums P(t) at
t = floor(N/q), computed by a Min_25 sieve.  For N^(1/3) <= p <= sqrt(N),
non-smooth cofactors have a unique prime factor q > p, giving
psi(v, p) = v - sum_m (pi(v/m) - pi(p)) with pi sieved up to N^(2/3).
For smaller p, psi(v, p) for all quotient values v = floor(N/i) is built
prime by prime with the recurrence psi(v, p) = psi(v, p_prev) +
psi(v/p, p), implemented as range additions over the quotient values.
Everything is accumulated modulo 10^9.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
static const long long MOD = 1000000000LL;
static long long isqrt_ll(long long n) {
    long long r = sqrtl((long double)n);
    while ((__int128)(r + 1) * (r + 1) <= n) r++;
    while ((__int128)r * r > n) r--;
    return r;
}
static long long icbrt_ll(long long n) {
    long long r = cbrtl((long double)n);
    while ((__int128)(r + 1) * (r + 1) * (r + 1) <= n) r++;
    while ((__int128)r * r * r > n) r--;
    return r;
}
int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    long long S = isqrt_ll(N);
    long long C = icbrt_ll(N);
    /* Distinct values floor(N/i), ascending. */
    int cap = (int)(2 * S + 10);
    long long *vals = malloc(sizeof(long long) * cap);
    int nv = 0;
    for (long long i = 1; i <= N; ) {
        long long q = N / i;
        vals[nv++] = q;
        i = N / q + 1;
    }
    for (int i = 0, j = nv - 1; i < j; i++, j--) {
        long long tmp = vals[i]; vals[i] = vals[j]; vals[j] = tmp;
    }
    /* index of x in vals, for x of the form floor(N/t) or x <= S */
    #define IDX(x) ((x) <= S ? (int)((x) - 1) : (int)(nv - N / (x)))
    /* Sieve primes up to S. */
    unsigned char *comp = calloc(S + 1, 1);
    int *primes = malloc(sizeof(int) * (S + 1));
    int pi_count = 0;
    for (long long i = 2; i <= S; i++) {
        if (!comp[i]) {
            primes[pi_count++] = (int)i;
            if (i * i <= S)
                for (long long j = i * i; j <= S; j += i) comp[j] = 1;
        }
    }
    long long answer = 0;
    /* ---- Large p > S: Min_25 prime sums ---- */
    unsigned __int128 *sarr = malloc(sizeof(unsigned __int128) * nv);
    for (int i = 0; i < nv; i++) {
        unsigned __int128 v = (unsigned __int128)vals[i];
        sarr[i] = v * (v + 1) / 2 - 1;
    }
    unsigned __int128 prime_sum_before = 0;
    for (int pi_i = 0; pi_i < pi_count; pi_i++) {
        long long p = primes[pi_i];
        long long p2 = p * p;
        if (p2 > N) break;
        for (int idx = nv - 1; idx >= 0 && vals[idx] >= p2; idx--) {
            long long w = vals[idx] / p;
            int idxw = IDX(w);
            sarr[idx] -= (unsigned __int128)p * (sarr[idxw] - prime_sum_before);
        }
        prime_sum_before += (unsigned __int128)p;
    }
    long long qmax = N / (S + 1);
    for (long long q = 1; q <= qmax; q++) {
        long long hi_t = N / q;
        long long lo_t = N / (q + 1);
        if (lo_t < S) lo_t = S;
        if (hi_t <= lo_t) continue;
        unsigned __int128 psum = sarr[IDX(hi_t)] - sarr[IDX(lo_t)];
        long long term = (long long)(psum % (unsigned __int128)MOD);
        answer = (answer + (q % MOD) * term) % MOD;
    }
    free(sarr);
    /* ---- Middle p: C <= p <= S, pi sieve up to N/C ---- */
    if (C >= 2) {
        long long Lpi = N / C;
        unsigned char *comp2 = calloc(Lpi + 1, 1);
        for (long long i = 2; i * i <= Lpi; i++) {
            if (!comp2[i]) {
                for (long long j = i * i; j <= Lpi; j += i) comp2[j] = 1;
            }
        }
        int *pi_arr = malloc(sizeof(int) * (Lpi + 1));
        int running = 0;
        pi_arr[0] = 0;
        if (Lpi >= 1) pi_arr[1] = 0;
        for (long long i = 2; i <= Lpi; i++) {
            if (!comp2[i]) running++;
            pi_arr[i] = running;
        }
        free(comp2);
        for (int pi_i = 0; pi_i < pi_count; pi_i++) {
            long long p = primes[pi_i];
            if (p < C) continue;
            long long v = N / p;
            long long mmax = v / (p + 1);
            int pip = pi_arr[p];
            long long sub = 0;
            for (long long m = 1; m <= mmax; m++) sub += pi_arr[v / m] - pip;
            long long psi = v - sub;
            answer = (answer + (p % MOD) * (psi % MOD)) % MOD;
        }
        free(pi_arr);
    }
    /* ---- Small p < C: psi DP over quotient values ---- */
    if (C > 2) {
        uint64_t *cdp = malloc(sizeof(uint64_t) * nv);
        for (int i = 0; i < nv; i++) cdp[i] = 1;
        for (int pi_i = 0; pi_i < pi_count; pi_i++) {
            long long p = primes[pi_i];
            if (p >= C) break;
            int lo_idx = 0, hi_idx = 0;
            for (int widx = 0; widx < nv; widx++) {
                __int128 low128 = (__int128)p * vals[widx];
                if (low128 > N) break;
                long long low = (long long)low128;
                long long high = low + p - 1;
                if (high > N) high = N;
                while (lo_idx < nv && vals[lo_idx] < low) lo_idx++;
                if (hi_idx < lo_idx) hi_idx = lo_idx;
                while (hi_idx < nv && vals[hi_idx] <= high) hi_idx++;
                uint64_t add = cdp[widx];
                for (int vidx = lo_idx; vidx < hi_idx; vidx++) cdp[vidx] += add;
            }
            uint64_t psi = cdp[IDX(N / p)];
            answer = (answer + (p % MOD) * (long long)(psi % (uint64_t)MOD)) % MOD;
        }
        free(cdp);
    }
    printf("%lld\n", answer % MOD);
    return 0;
}
"""


def f_value(n):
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
    return f_value(201820182018)


if __name__ == "__main__":
    print(solve())

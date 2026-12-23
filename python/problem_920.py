"""Problem 920: Sum of minimal tau numbers not exceeding 10^16.
Approach: For each k up to the maximum divisor count below 10^16, which is
41472 (found by searching nonincreasing exponent patterns), write
k as a product of factors (e_i+1); the e_i are the exponents in the prime
factorisation of a candidate x with tau(x)=k.  For x to be divisible by k,
every prime dividing k must occur in x with exponent at least its exponent
in k, and any further primes in x may be taken to be the smallest available
primes.  Minimising x over the assignments of exponents to those primes
(embedded C helper) gives m(k); sum those m(k) not exceeding 10^16.
Answer: 1154027691000533893
Link: https://projecteuler.net/problem=920
"""
import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long ull;
typedef __int128 i128;
static ull CAP;
static ull best;
static int Kglob;
static int distinct_primes[16], distinct_exps[16], ndistinct;
static int primes_list[64], nprimes;
static int factors_arr[32];

static ull mul_cap(ull a, ull b, ull cap) {
    i128 v = (i128)a * b;
    return v > cap ? cap + 1 : (ull)v;
}
static ull pow_cap(ull p, int e, ull cap) {
    ull r = 1;
    while (e--) {
        r = mul_cap(r, p, cap);
        if (r > cap) return r;
    }
    return r;
}

/* Assignment of exponent multiset to primes, minimising the product. */
static int assign_primes[32], assign_lower[32], assign_r;
static int exp_vals[32], exp_counts[32], nexp_vals;
static void assign_rec(int pos, ull current) {
    if (current >= best) return;
    if (pos == assign_r) { best = current; return; }
    /* Lower bound: remaining exponents descending onto remaining primes. */
    int rem[32], nr = 0;
    for (int i = 0; i < nexp_vals; i++)
        for (int j = 0; j < exp_counts[i]; j++) rem[nr++] = exp_vals[i];
    for (int i = 0; i < nr; i++)
        for (int j = i + 1; j < nr; j++)
            if (rem[j] > rem[i]) { int t = rem[i]; rem[i] = rem[j]; rem[j] = t; }
    ull bound = current;
    for (int i = 0; i < nr; i++) {
        bound = mul_cap(bound, pow_cap(assign_primes[pos + i], rem[i], best), best);
        if (bound >= best) return;
    }
    int p = assign_primes[pos];
    for (int i = 0; i < nexp_vals; i++) {
        if (exp_counts[i] == 0 || exp_vals[i] < assign_lower[pos]) continue;
        ull val = mul_cap(current, pow_cap(p, exp_vals[i], best), best);
        if (val >= best) continue;
        exp_counts[i]--;
        assign_rec(pos + 1, val);
        exp_counts[i]++;
    }
}

static void process_partition(int r) {
    if (r < ndistinct) return;
    int plist[32], np = 0;
    for (int i = 0; i < ndistinct; i++) plist[np++] = distinct_primes[i];
    for (int i = 0; np < r && i < nprimes; i++) {
        int p = primes_list[i], found = 0;
        for (int j = 0; j < np; j++) if (plist[j] == p) found = 1;
        if (!found) plist[np++] = p;
    }
    if (np < r) return;
    for (int i = 0; i < r; i++)
        for (int j = i + 1; j < r; j++)
            if (plist[j] < plist[i]) { int t = plist[i]; plist[i] = plist[j]; plist[j] = t; }
    int lower[32], exps[32];
    for (int i = 0; i < r; i++) {
        lower[i] = 1;
        for (int j = 0; j < ndistinct; j++)
            if (distinct_primes[j] == plist[i] && distinct_exps[j] > lower[i])
                lower[i] = distinct_exps[j];
        exps[i] = factors_arr[i] - 1;
    }
    int exps_desc[32];
    memcpy(exps_desc, exps, sizeof(int) * r);
    for (int i = 0; i < r; i++)
        for (int j = i + 1; j < r; j++)
            if (exps_desc[j] > exps_desc[i]) { int t = exps_desc[i]; exps_desc[i] = exps_desc[j]; exps_desc[j] = t; }
    ull val = 1;
    for (int i = 0; i < r; i++) {
        val = mul_cap(val, pow_cap(plist[i], exps_desc[i], best), best);
        if (val >= best) return;
    }
    int ok = 1;
    for (int i = 0; i < r; i++) if (exps_desc[i] < lower[i]) ok = 0;
    if (ok) { best = val; return; }
    assign_r = r;
    memcpy(assign_primes, plist, sizeof(int) * r);
    memcpy(assign_lower, lower, sizeof(int) * r);
    nexp_vals = 0;
    for (int i = 0; i < r; i++) {
        int found = -1;
        for (int j = 0; j < nexp_vals; j++) if (exp_vals[j] == exps[i]) found = j;
        if (found >= 0) exp_counts[found]++;
        else { exp_vals[nexp_vals] = exps[i]; exp_counts[nexp_vals] = 1; nexp_vals++; }
    }
    assign_rec(0, 1);
}

static void gen_partitions(int rem, int min_f, int depth) {
    if (rem == 1) { process_partition(depth); return; }
    for (int f = min_f; (long long)f * f <= rem; f++) {
        if (rem % f == 0) {
            factors_arr[depth] = f;
            gen_partitions(rem / f, f, depth + 1);
        }
    }
    if (rem >= min_f) {
        factors_arr[depth] = rem;
        process_partition(depth + 1);
    }
}

int main(int argc, char **argv) {
    CAP = strtoull(argv[1], NULL, 10);
    int kmax = atoi(argv[2]);
    int *is_composite = calloc(1000, sizeof(int));
    for (int i = 2; i < 1000; i++) if (!is_composite[i]) {
        primes_list[nprimes++] = i;
        for (int j = i * i; j < 1000; j += i) is_composite[j] = 1;
    }
    i128 total = 0;
    for (int k = 1; k <= kmax; k++) {
        if (k == 1) { if (CAP >= 1) total += 1; continue; }
        Kglob = k;
        int n = k; ndistinct = 0;
        for (int i = 0; i < nprimes && primes_list[i] * primes_list[i] <= n; i++) {
            int p = primes_list[i];
            if (n % p == 0) {
                int e = 0;
                while (n % p == 0) { n /= p; e++; }
                distinct_primes[ndistinct] = p;
                distinct_exps[ndistinct] = e;
                ndistinct++;
            }
        }
        if (n > 1) {
            distinct_primes[ndistinct] = n;
            distinct_exps[ndistinct] = 1;
            ndistinct++;
        }
        best = CAP + 1;
        gen_partitions(k, 2, 0);
        if (best <= CAP) total += best;
    }
    char buf[64]; int pos = 0; char rev[64]; int rp = 0;
    if (total == 0) rev[rp++] = '0';
    while (total) { rev[rp++] = '0' + (int)(total % 10); total /= 10; }
    while (rp) buf[pos++] = rev[--rp];
    buf[pos] = 0;
    printf("%s\n", buf);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "tau.c")
        exe = os.path.join(tmp, "tau")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(10**16), "41472"],
            check=True,
            capture_output=True,
            text=True,
        )
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

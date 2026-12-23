"""Problem 636: Restricted factorisations of 1000000!.
https://projecteuler.net/problem=636
Approach: Label the ten bases, with exponents 1,2,2,3,3,3,4,4,4,4, and
use inclusion-exclusion (Mobius inversion on the partition lattice) to
force them distinct.  For a partition merging bases into blocks with
exponent sums c_i, the number of assignments is prod_p f_C(E_p), where
E_p is the exponent of p in N! and f_C(E) counts solutions of
sum c_i x_i = E.  Partitions where the exponent-1 base is merged
contribute zero (primes in (N/2, N] have E_p = 1), leaving 384 distinct
coefficient multisets after grouping.  A compiled helper evaluates each
f_C up to max E_p by coin-change DP, raises values to the multiplicities
of the E_p, and sums with the Mobius weights; dividing by 2!3!4! removes
the ordering within each exponent group.
"""
import os
import subprocess
import tempfile
from collections import Counter, defaultdict
from math import factorial

MOD = 1_000_000_007

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const long long MOD = 1000000007LL;
static long long modpow(long long a, long long e) {
    long long r = 1;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
int main(void) {
    int G, D;
    int Emax;
    if (scanf("%d %d %d", &G, &Emax, &D) != 3) return 1;
    int *Evals = malloc(sizeof(int) * D);
    long long *Ecnt = malloc(sizeof(long long) * D);
    for (int i = 0; i < D; i++) scanf("%d %lld", &Evals[i], &Ecnt[i]);
    long long *weights = malloc(sizeof(long long) * G);
    int *ks = malloc(sizeof(int) * G);
    int *coeffs = malloc(sizeof(int) * G * 10);
    for (int g = 0; g < G; g++) {
        scanf("%lld %d", &weights[g], &ks[g]);
        for (int i = 0; i < ks[g]; i++) scanf("%d", &coeffs[g * 10 + i]);
    }
    long long total = 0;
    #pragma omp parallel reduction(+:total)
    {
        unsigned int *dp = malloc(sizeof(unsigned int) * (Emax + 1));
        #pragma omp for schedule(dynamic, 1)
        for (int g = 0; g < G; g++) {
            memset(dp, 0, sizeof(unsigned int) * (Emax + 1));
            dp[0] = 1;
            for (int i = 0; i < ks[g]; i++) {
                int c = coeffs[g * 10 + i];
                for (int e = c; e <= Emax; e++) {
                    unsigned int v = dp[e] + dp[e - c];
                    if (v >= (unsigned int)MOD) v -= (unsigned int)MOD;
                    dp[e] = v;
                }
            }
            long long prod = 1;
            for (int i = 0; i < D; i++) {
                if (dp[Evals[i]] == 0) { prod = 0; break; }
                prod = prod * modpow(dp[Evals[i]], Ecnt[i]) % MOD;
            }
            total += weights[g] * prod % MOD;
        }
        free(dp);
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def coefficient_groups():
    """Map coefficient multiset -> total Mobius weight."""
    exps = [2, 2, 3, 3, 3, 4, 4, 4, 4]
    groups = defaultdict(int)
    assign = [0] * 9

    def rec(i, nblocks):
        if i == 9:
            blocks = [[] for _ in range(nblocks)]
            for idx, b in enumerate(assign):
                blocks[b].append(exps[idx])
            coeffs = tuple(sorted([1] + [sum(b) for b in blocks]))
            weight = 1
            for b in blocks:
                weight *= ((-1) ** (len(b) - 1)) * factorial(len(b) - 1)
            groups[coeffs] += weight
            return
        for b in range(nblocks + 1):
            assign[i] = b
            rec(i + 1, max(nblocks, b + 1))

    rec(0, 0)
    return groups


def exponent_counts(n):
    """Counter of E_p over primes p <= n, E_p = exponent of p in n!."""
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    counts = Counter()
    for p in range(2, n + 1):
        if sieve[p]:
            e = 0
            t = n // p
            while t:
                e += t
                t //= p
            counts[e] += 1
    return counts


def f_value(n):
    groups = coefficient_groups()
    counts = exponent_counts(n)
    emax = max(counts)
    lines = [f"{len(groups)} {emax} {len(counts)}"]
    for e in sorted(counts):
        lines.append(f"{e} {counts[e]}")
    for coeffs, weight in groups.items():
        lines.append(
            f"{weight % MOD} {len(coeffs)} " + " ".join(map(str, coeffs))
        )
    data = "\n".join(lines) + "\n"
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(
            ["gcc", "-O2", "-fopenmp", "-o", exe, src], check=True
        )
        out = subprocess.run(
            [exe], input=data, capture_output=True, text=True, check=True
        )
    total = int(out.stdout.strip())
    return total * pow(288, MOD - 2, MOD) % MOD


def solve():
    return f_value(1_000_000)


if __name__ == "__main__":
    print(solve())

"""Problem 606: Last nine digits of the sum of integers up to 10^36 with
exactly 252 gozinta chains.
https://projecteuler.net/problem=606
Approach: The chain count depends only on the prime exponents. Writing
g(e) for the count for an exponent vector, the previous element of a chain
can be any proper divisor, which gives a recurrence over sub-vectors;
evaluating it shows the only exponent pattern giving 252 is (3, 3) (the
count grows when an exponent is raised or a prime is added, so the search
prunes). Hence the integers are (pq)^3 with p < q prime and pq <= 10^12.
The sum over q for fixed p needs prime cube sums up to 10^12/p, computed
for all needed arguments at once by a Min_25 sieve in a compiled helper.
"""
import math
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MOD 1000000000LL
int main(int argc, char **argv){
    long long N = atoll(argv[1]);  /* bound for pq */
    long long m = sqrtl((long double)N);
    while((m + 1) * (m + 1) <= N) m++;
    while(m * m > N) m--;
    long long *vals = malloc((2 * m + 5) * sizeof(long long));
    int sz = 0;
    for(long long i = 1; i <= N; ){
        long long q = N / i;
        vals[++sz] = q;
        i = N / q + 1;
    }
    for(int i = 1, j = sz; i < j; i++, j--){
        long long t = vals[i]; vals[i] = vals[j]; vals[j] = t;
    }
    int *small_id = malloc((m + 1) * sizeof(int));
    int *large_id = malloc((m + 1) * sizeof(int));
    for(long long i = 0; i <= m; i++) small_id[i] = large_id[i] = -1;
    for(int i = 1; i <= sz; i++){
        long long v = vals[i];
        if(v <= m) small_id[v] = i;
        else large_id[N / v] = i;
    }
    /* S[i] = sum of p^3 over primes p <= vals[i], modulo 10^9 */
    long long *S = malloc((sz + 1) * sizeof(long long));
    for(int i = 1; i <= sz; i++){
        long long v = vals[i];
        __int128 t = (__int128)v * (v + 1) / 2;
        long long tm = (long long)(t % MOD);
        S[i] = (tm * tm - 1) % MOD;
        if(S[i] < 0) S[i] += MOD;
    }
    char *comp = calloc(m + 1, 1);
    for(long long p = 2; p <= m; p++){
        if(comp[p]) continue;
        if(p * p <= m)
            for(long long j = p * p; j <= m; j += p) comp[j] = 1;
        long long p2 = p * p;
        if(p2 > N) break;
        long long sprev = S[small_id[p - 1]];
        long long p3mod = (p % MOD) * (p % MOD) % MOD * (p % MOD) % MOD;
        for(int i = sz; i >= 1 && vals[i] >= p2; i--){
            long long child = vals[i] / p;
            int cid = (child <= m) ? small_id[child] : large_id[N / child];
            long long diff = S[cid] - sprev;
            if(diff < 0) diff += MOD;
            S[i] -= p3mod * diff % MOD;
            if(S[i] < 0) S[i] += MOD;
        }
    }
    long long total = 0;
    for(long long p = 2; p <= m; p++){
        if(comp[p]) continue;
        long long L = N / p;
        int idL = (L <= m) ? small_id[L] : large_id[N / L];
        long long diff = S[idL] - S[small_id[p]];
        if(diff < 0) diff += MOD;
        long long p3mod = (p % MOD) * (p % MOD) % MOD * (p % MOD) % MOD;
        total = (total + p3mod * diff) % MOD;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def gozinta_sum_last_nine(limit):
    bound = round(limit ** (1 / 3))  # pq <= bound, since (pq)^3 <= limit
    while (bound + 1) ** 3 <= limit:
        bound += 1
    while bound**3 > limit:
        bound -= 1
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "gozinta.c")
        binary = os.path.join(tmp, "gozinta")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary, str(bound)], text=True)
    return f"{int(output):09d}"


def solve():
    return gozinta_sum_last_nine(10**36)


if __name__ == "__main__":
    print(solve())

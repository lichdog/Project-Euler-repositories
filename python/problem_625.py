"""Problem 625: G(10^11) modulo 998244353, where G sums gcd(i, j) over
1 <= i <= j <= N.
https://projecteuler.net/problem=625
Approach: By symmetry G = (S + N(N+1)/2)/2 where S sums gcd over all
pairs. Grouping pairs by their gcd gives S = sum_d d*(2*Phi(N/d)-1),
with Phi the summatory totient. Phi at all values floor(N/i) is computed
by the Du Jiao sieve identity Phi(n) = n(n+1)/2 - sum Phi(n/l) over
grouped intervals, with totients precomputed up to 10^7, in a compiled
helper. Everything is done modulo the prime.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MOD 998244353LL
static long long Nglob, mglob;
static int *small_id, *large_id;
static inline int get_id(long long x){
    return x <= mglob ? small_id[x] : large_id[Nglob / x];
}
int main(int argc, char **argv){
    long long N = atoll(argv[1]);
    Nglob = N;
    long long L = 10000000LL;
    if(L > N) L = N;
    /* linear sieve for phi up to L, then prefix sums modulo MOD in place */
    int *phi = malloc((L + 1) * sizeof(int));
    int *primes = malloc((L / 10 + 100) * sizeof(int));
    char *comp = calloc(L + 1, 1);
    int nprimes = 0;
    phi[0] = 0;
    if(L >= 1) phi[1] = 1;
    for(long long i = 2; i <= L; i++){
        if(!comp[i]){
            primes[nprimes++] = (int)i;
            phi[i] = (int)(i - 1);
        }
        for(int j = 0; j < nprimes; j++){
            long long p = primes[j];
            if(i * p > L) break;
            comp[i * p] = 1;
            if(i % p == 0){
                phi[i * p] = phi[i] * (int)p;
                break;
            } else {
                phi[i * p] = phi[i] * (int)(p - 1);
            }
        }
    }
    long long running = 0;
    for(long long i = 1; i <= L; i++){
        running += phi[i];
        if(running >= MOD) running %= MOD;
        phi[i] = (int)running;
    }
    /* distinct values of floor(N/i) */
    long long m = sqrtl((long double)N);
    while((m + 1) * (m + 1) <= N) m++;
    while(m * m > N) m--;
    mglob = m;
    long long *vals = malloc((2 * m + 5) * sizeof(long long));
    int sz = 0;
    for(long long i = 1; i <= N; ){
        long long q = N / i;
        vals[++sz] = q;
        i = N / q + 1;
    }
    for(int i = 1, j = sz; i < j; i++, j--){
        long long tmp = vals[i]; vals[i] = vals[j]; vals[j] = tmp;
    }
    small_id = malloc((m + 1) * sizeof(int));
    large_id = malloc((m + 1) * sizeof(int));
    for(long long i = 0; i <= m; i++) small_id[i] = large_id[i] = -1;
    for(int i = 1; i <= sz; i++){
        long long v = vals[i];
        if(v <= m) small_id[v] = i;
        else large_id[N / v] = i;
    }
    long long *Phi = malloc((sz + 1) * sizeof(long long));
    for(int i = 1; i <= sz; i++){
        long long v = vals[i];
        if(v <= L){
            Phi[i] = phi[v];
            continue;
        }
        __int128 sum = 0;
        long long l = 2;
        while(l <= v){
            long long q = v / l;
            long long r = v / q;
            sum += (__int128)(r - l + 1) * Phi[get_id(q)];
            l = r + 1;
        }
        long long vm = v % MOD;
        long long tri = vm * ((vm + 1) % MOD) % MOD;
        tri = tri * ((MOD + 1) / 2) % MOD;
        long long result = (tri - (long long)(sum % MOD)) % MOD;
        if(result < 0) result += MOD;
        Phi[i] = result;
    }
    long long S = 0;
    long long l = 1;
    while(l <= N){
        long long q = N / l;
        long long r = N / q;
        __int128 sum_d = (__int128)(l + r) * (r - l + 1) / 2;
        long long c = (2 * Phi[get_id(q)] - 1) % MOD;
        if(c < 0) c += MOD;
        S = (S + (long long)(sum_d % MOD) * c) % MOD;
        l = r + 1;
    }
    long long nm = N % MOD;
    long long diag = nm * ((nm + 1) % MOD) % MOD * ((MOD + 1) / 2) % MOD;
    long long ans = (S + diag) % MOD * ((MOD + 1) / 2) % MOD;
    printf("%lld\n", ans);
    return 0;
}
"""


def gcd_sum(n):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "gcd.c")
        binary = os.path.join(tmp, "gcd")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(output)


def solve():
    return gcd_sum(10**11)


if __name__ == "__main__":
    print(solve())

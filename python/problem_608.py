"""Problem 608: D(200!, 10^12) modulo 10^9+7, where D(m, n) sums the
divisor counts of kd over divisors d of m and k up to n.
https://projecteuler.net/problem=608
Approach: For a prime p <= 200 with exponent E in 200!, summing over the
exponent of p in d gives a factor (E+1)(alpha+1+E/2) where alpha is the
exponent in k; for p > 200 the factor is alpha+1. So D is a constant times
the summatory function of a multiplicative function f' with f'(p^a) =
1 + a/(1+E/2) for p <= 200 and a+1 otherwise. That summatory function is
evaluated by recursion on the smallest prime factor, using a Min_25 sieve
for prime counts (hence prime sums of f') at all values floor(N/i), in a
compiled helper.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MOD 1000000007LL
static long long Nglob, mglob;
static long long *vals;
static long long *cntpi;
static int *small_id, *large_id;
static int *primes, nprimes, tglob, pi_t;
static long long inv_c[100000];
static long long *pref_delta;

static long long modpow(long long a, long long e){
    long long r = 1;
    while(e){
        if(e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
static inline int get_id(long long x){
    return x <= mglob ? small_id[x] : large_id[Nglob / x];
}
static inline long long prime_sum(long long n, int idx){
    long long pi_n = cntpi[get_id(n)];
    long long result = 2 * (pi_n - idx) % MOD;
    int up = pi_n < pi_t ? (int)pi_n : pi_t;
    if(up > idx) result -= pref_delta[up] - pref_delta[idx];
    result %= MOD;
    if(result < 0) result += MOD;
    return result;
}
static long long H(long long n, int idx){
    if(idx >= nprimes || primes[idx] > n) return 0;
    if((long long)primes[idx] * primes[idx] > n)
        return prime_sum(n, idx);
    long long result = prime_sum(n, idx);
    for(int i = idx; i < nprimes; i++){
        long long p = primes[i];
        if(p * p > n) break;
        long long pe = p;
        int e = 1;
        while(pe <= n){
            long long fv = (p <= tglob) ? (1 + e * inv_c[p]) % MOD : e + 1;
            if(e >= 2){
                result += fv;
                if(result >= MOD) result -= MOD;
            }
            if(i + 1 < nprimes && n / pe >= primes[i + 1]){
                long long child = n / pe;
                long long sub;
                if((long long)primes[i + 1] * primes[i + 1] > child)
                    sub = prime_sum(child, i + 1);
                else
                    sub = H(child, i + 1);
                result = (result + fv * sub) % MOD;
            }
            if(pe > n / p) break;
            pe *= p;
            e++;
        }
    }
    return result;
}
int main(int argc, char **argv){
    int t = atoi(argv[1]);
    long long N = atoll(argv[2]);
    tglob = t;
    Nglob = N;
    long long m = sqrtl((long double)N);
    while((m + 1) * (m + 1) <= N) m++;
    while(m * m > N) m--;
    mglob = m;
    long long pbound = m + 10000;
    char *comp = calloc(pbound + 1, 1);
    primes = malloc((pbound + 1) * sizeof(int));
    nprimes = 0;
    for(long long i = 2; i <= pbound; i++){
        if(!comp[i]){
            primes[nprimes++] = (int)i;
            if(i * i <= pbound)
                for(long long j = i * i; j <= pbound; j += i) comp[j] = 1;
        }
    }
    vals = malloc((2 * m + 5) * sizeof(long long));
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
    cntpi = malloc((sz + 1) * sizeof(long long));
    for(int i = 1; i <= sz; i++) cntpi[i] = vals[i] - 1;
    for(int pi = 0; pi < nprimes; pi++){
        long long p = primes[pi];
        long long p2 = p * p;
        if(p2 > N) break;
        long long cntprev = cntpi[get_id(p - 1)];
        for(int i = sz; i >= 1 && vals[i] >= p2; i--)
            cntpi[i] -= cntpi[get_id(vals[i] / p)] - cntprev;
    }
    long long Cprod = 1, prod_c = 1;
    pi_t = 0;
    pref_delta = calloc(nprimes + 1, sizeof(long long));
    for(int i = 0; i < nprimes; i++){
        long long p = primes[i];
        long long delta = 0;
        if(p <= t){
            pi_t++;
            long long E = 0;
            for(long long q = t / p; q > 0; q /= p) E += q;
            Cprod = Cprod * (E + 1) % MOD;
            prod_c = prod_c * ((E + 2) % MOD) % MOD * modpow(2, MOD - 2) % MOD;
            inv_c[p] = 2 * modpow(E + 2, MOD - 2) % MOD;
            delta = (1 - inv_c[p] + MOD) % MOD;
        }
        pref_delta[i + 1] = (pref_delta[i] + delta) % MOD;
    }
    /* Top level split over the smallest prime factor, in parallel. */
    long long total = prime_sum(N, 0);
    long long branch_sum = 0;
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:branch_sum)
    for(int i = 0; i < nprimes; i++){
        long long p = primes[i];
        if(p * p > N) continue;
        long long pe = p;
        int e = 1;
        long long branch = 0;
        while(pe <= N){
            long long fv = (p <= tglob) ? (1 + e * inv_c[p]) % MOD : e + 1;
            if(e >= 2) branch += fv;
            if(i + 1 < nprimes && N / pe >= primes[i + 1]){
                long long child = N / pe;
                long long sub;
                if((long long)primes[i + 1] * primes[i + 1] > child)
                    sub = prime_sum(child, i + 1);
                else
                    sub = H(child, i + 1);
                branch = (branch + fv * sub) % MOD;
            }
            if(pe > N / p) break;
            pe *= p;
            e++;
        }
        branch_sum += branch % MOD;
    }
    long long h = (total + branch_sum) % MOD;
    long long ans = Cprod * prod_c % MOD * ((1 + h) % MOD) % MOD;
    printf("%lld\n", ans);
    return 0;
}
"""


def divisor_sum(t, n):
    """D(t!, n) modulo 10^9+7."""
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "divisor.c")
        binary = os.path.join(tmp, "divisor")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary, str(t), str(n)], text=True)
    return int(output)


def solve():
    return divisor_sum(200, 10**12)


if __name__ == "__main__":
    print(solve())

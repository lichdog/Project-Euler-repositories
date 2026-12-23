"""Problem 611: Number of open doors up to 10^12, where door d is toggled
once for each pair of distinct positive squares summing to d.
https://projecteuler.net/problem=611
Approach: The signed ordered representation count for d as a sum of two
squares is 4t, where t is zero if some prime 3 mod 4 has odd exponent and
otherwise the product of (exponent+1) over primes 1 mod 4. Comparing with
the distinct positive representations shows the door is open exactly when
either t = 2 mod 4, or d is a square or twice a square and t = 3 mod 4.
The first case means d = 2^a * p * w^2 with p prime 1 mod 4, w odd and
v_p(w) even; summing over a and w needs prime counts in the progression
1 mod 4 at arguments floor(N / (2^a w^2)), supplied by a Min_25 sieve.
The second case is counted directly over c with d = c^2 or 2c^2.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static long long Nglob, mglob;
static long long *vals;
static long long *cnt1, *cnt3;
static int *small_id, *large_id;
static inline int get_id(long long x){
    return x <= mglob ? small_id[x] : large_id[Nglob / x];
}
int main(int argc, char **argv){
    long long N = atoll(argv[1]);
    Nglob = N;
    long long m = sqrtl((long double)N);
    while((m + 1) * (m + 1) <= N) m++;
    while(m * m > N) m--;
    mglob = m;
    /* primes up to m */
    char *comp = calloc(m + 1, 1);
    int *primes = malloc((m + 1) * sizeof(int));
    int nprimes = 0;
    for(long long i = 2; i <= m; i++){
        if(!comp[i]){
            primes[nprimes++] = (int)i;
            if(i * i <= m)
                for(long long j = i * i; j <= m; j += i) comp[j] = 1;
        }
    }
    /* Min_25 prime counts in residue classes 1 and 3 modulo 4 */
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
    cnt1 = malloc((sz + 1) * sizeof(long long));
    cnt3 = malloc((sz + 1) * sizeof(long long));
    for(int i = 1; i <= sz; i++){
        long long v = vals[i];
        cnt1[i] = (v + 3) / 4 - 1;
        if(cnt1[i] < 0) cnt1[i] = 0;
        cnt3[i] = (v + 1) / 4;
    }
    for(int pi = 0; pi < nprimes; pi++){
        long long p = primes[pi];
        if(p == 2) continue;
        long long p2 = p * p;
        if(p2 > N) break;
        int idprev = get_id(p - 1);
        long long prev1 = cnt1[idprev], prev3 = cnt3[idprev];
        for(int i = sz; i >= 1 && vals[i] >= p2; i--){
            int cid = get_id(vals[i] / p);
            if(p % 4 == 1){
                cnt1[i] -= cnt1[cid] - prev1;
                cnt3[i] -= cnt3[cid] - prev3;
            } else {
                cnt1[i] -= cnt3[cid] - prev3;
                cnt3[i] -= cnt1[cid] - prev1;
            }
        }
    }
    /* smallest prime factors up to m, for factoring w and c */
    int *spf = calloc(m + 1, sizeof(int));
    for(int i = 0; i < nprimes; i++){
        long long p = primes[i];
        if(p * p > m) break;
        for(long long j = p * p; j <= m; j += p)
            if(!spf[j]) spf[j] = (int)p;
    }
    for(long long i = 2; i <= m; i++) if(!spf[i]) spf[i] = (int)i;

    /* Case A: d = 2^a * p * w^2, p prime 1 mod 4, w odd, v_p(w) even */
    long long total = 0;
    long long wmax = sqrtl((long double)N / 5.0L);
    while((wmax + 1) * (wmax + 1) * 5 <= N) wmax++;
    while(wmax * wmax * 5 > N) wmax--;
    for(long long w = 1; w <= wmax; w += 2){
        /* bad primes: p | w, p = 1 mod 4, v_p(w) odd */
        long long bad[16];
        int nbad = 0;
        long long x = w;
        while(x > 1){
            long long p = spf[x];
            int e = 0;
            while(x % p == 0){ x /= p; e ^= 1; }
            if(e && p % 4 == 1) bad[nbad++] = p;
        }
        __int128 denom = (__int128)w * w;
        for(int a = 0; denom * 5 <= N; a++, denom *= 2){
            long long L = (long long)(N / denom);
            long long cnt = cnt1[get_id(L)];
            for(int i = 0; i < nbad; i++)
                if(bad[i] <= L) cnt--;
            total += cnt;
        }
    }
    /* Case B: d = c^2 or 2c^2, odd number of primes 1 mod 4 dividing c
       to an odd power */
    char *parity = calloc(m + 1, 1);
    for(long long c = 2; c <= m; c++){
        long long p = spf[c];
        parity[c] = parity[c / p] ^ (p % 4 == 1);
    }
    long long cmax2 = sqrtl((long double)N / 2.0L);
    while(2 * (cmax2 + 1) * (cmax2 + 1) <= N) cmax2++;
    while(2 * cmax2 * cmax2 > N) cmax2--;
    for(long long c = 1; c <= m; c++)
        if(parity[c]) total++;
    for(long long c = 1; c <= cmax2; c++)
        if(parity[c]) total++;
    printf("%lld\n", total);
    return 0;
}
"""


def open_doors(n):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "doors.c")
        binary = os.path.join(tmp, "doors")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(output)


def solve():
    return open_doors(10**12)


if __name__ == "__main__":
    print(solve())

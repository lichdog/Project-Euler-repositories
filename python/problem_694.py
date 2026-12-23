"""Problem 694: Cube-full Divisors.
https://projecteuler.net/problem=694
Approach: Swapping summation, S(N) = sum over cube-full d <= N of floor(N/d).
Every cube-full d is uniquely x^3 * y where y is cube-free (each prime
exponent at most 2) and every prime dividing y also divides x: writing an
exponent e = 3q + r with r in {0,1,2} puts q into x and r into y, and
r > 0 forces q >= 1. A compiled helper loops over x <= N^(1/3), factors it
with a smallest-prime sieve, and enumerates the y built from its distinct
prime factors with exponents 0..2.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
static ll N;
static __int128 total;
static int primes[8];
static void gen(int idx, int nprimes, ll y, ll bound, ll x3){
    if(idx == nprimes){
        total += N / (x3 * y);
        return;
    }
    ll yy = y;
    for(int e = 0; e <= 2; e++){
        if(yy > bound) break;
        gen(idx + 1, nprimes, yy, bound, x3);
        if(yy > bound / primes[idx]) break;
        yy *= primes[idx];
    }
}
int main(int argc, char **argv){
    N = atoll(argv[1]);
    int xmax = (int)cbrt((double)N) + 2;
    while((__int128)xmax * xmax * xmax > N) xmax--;
    while((__int128)(xmax + 1) * (xmax + 1) * (xmax + 1) <= N) xmax++;
    int *spf = calloc(xmax + 1, sizeof(int));
    for(int i = 2; i <= xmax; i++){
        if(!spf[i]){
            spf[i] = i;
            if((ll)i * i <= xmax)
                for(ll j = (ll)i * i; j <= xmax; j += i)
                    if(!spf[j]) spf[j] = i;
        }
    }
    total = 0;
    for(int x = 1; x <= xmax; x++){
        int nprimes = 0, t = x;
        while(t > 1){
            int p = spf[t];
            primes[nprimes++] = p;
            while(t % p == 0) t /= p;
        }
        ll x3 = (ll)x * x * x;
        gen(0, nprimes, 1, N / x3, x3);
    }
    char buf[64];
    int pos = 0;
    __int128 v = total;
    if(v == 0) buf[pos++] = '0';
    char rev[64];
    int rpos = 0;
    while(v > 0){ rev[rpos++] = '0' + (int)(v % 10); v /= 10; }
    while(rpos > 0) buf[pos++] = rev[--rpos];
    buf[pos] = '\0';
    printf("%s\n", buf);
    return 0;
}
"""


def solve(n=10**18):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "cubefull.c")
        binary = os.path.join(tmp, "cubefull")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())

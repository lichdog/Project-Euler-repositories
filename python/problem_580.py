"""Problem 580: Count squarefree Hilbert numbers below 10^16.
https://projecteuler.net/problem=580
Approach: Writing n = s*t^2 with s squarefree, n is a squarefree Hilbert
number exactly when s = 1 mod 4 and t is 1 or a prime q = 3 mod 4. Counting
squarefree s = 1 mod 4 up to X by Möbius inversion over odd d, the answer is
Q(X) + sum_q Q(X/q^2). A compiled helper sieves mu up to 10^8, evaluates the
sums for small q directly, and uses a precomputed table for large q.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static signed char *mu;
static long long Q1(long long X){
    long long total = 0;
    for(long long d = 1; d * d <= X; d += 2){
        int m = mu[d];
        if(!m) continue;
        long long Y = X / (d * d);
        total += m * ((Y - 1) / 4 + 1);
    }
    return total;
}
int main(int argc, char **argv){
    long long X = atoll(argv[1]) - 1;  /* count below the argument */
    int LIM = 100000000;
    while((long long)(LIM + 1) * (LIM + 1) <= X) LIM++;
    while((long long)LIM * LIM > X) LIM--;
    mu = malloc(LIM + 1);
    unsigned char *comp = calloc(LIM + 1, 1);
    int *primes = malloc(6000000 * sizeof(int));
    int np = 0;
    mu[1] = 1;
    for(int i = 2; i <= LIM; i++){
        if(!comp[i]){ primes[np++] = i; mu[i] = -1; }
        for(int j = 0; j < np; j++){
            long long v = (long long)i * primes[j];
            if(v > LIM) break;
            comp[v] = 1;
            if(i % primes[j] == 0){ mu[v] = 0; break; }
            mu[v] = -mu[i];
        }
    }
    long long total = Q1(X);
    const long long QSMALL = 1000000;
    for(int i = 0; i < np && primes[i] <= QSMALL; i++){
        int q = primes[i];
        if(q % 4 == 3 && (long long)q * q <= X)
            total += Q1(X / ((long long)q * q));
    }
    long long xmax = X / (QSMALL * QSMALL) + 1;
    unsigned char *sqfree = malloc(xmax + 1);
    memset(sqfree, 1, xmax + 1);
    for(long long d = 2; d * d <= xmax; d++)
        for(long long m = d * d; m <= xmax; m += d * d) sqfree[m] = 0;
    long long *pref = malloc((xmax + 1) * sizeof(long long));
    pref[0] = 0;
    for(long long i = 1; i <= xmax; i++)
        pref[i] = pref[i - 1] + (sqfree[i] && i % 4 == 1);
    for(int i = 0; i < np; i++){
        int q = primes[i];
        if(q <= QSMALL) continue;
        if((long long)q * q > X) break;
        if(q % 4 == 3) total += pref[X / ((long long)q * q)];
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve(limit=10**16):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "hilbert.c")
        binary = os.path.join(tmp, "hilbert")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-march=native", "-o", binary, source], check=True)
        output = subprocess.check_output([binary, str(limit)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())

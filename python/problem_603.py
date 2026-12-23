"""Problem 603: Sum of all substring values of the concatenation of the
first million primes repeated 10^12 times, modulo 10^9+7.
https://projecteuler.net/problem=603
Approach: A digit d at position i of a length-M string contributes
d*(i+1)*(10^(M-i)-1)/9. For K repeats of a block, summing over the copies
reduces to four aggregates of the block (digit sums weighted by position
and by inverse powers of ten) and two geometric sums in 10^L.
"""
import math
import os
import subprocess
import tempfile

import numpy as np

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const long long MOD = 1000000007LL;
static long long mul(long long a, long long b){
    return (long long)((__int128)a * b % MOD);
}
static long long modpow(long long a, long long e){
    long long r = 1;
    while(e){
        if(e & 1) r = mul(r, a);
        a = mul(a, a);
        e >>= 1;
    }
    return r;
}
int main(void){
    long long K;
    if(scanf("%lld", &K) != 1) return 1;
    char *s = NULL;
    size_t cap = 0;
    long long L = getline(&s, &cap, stdin);
    L = getline(&s, &cap, stdin);
    while(L > 0 && (s[L-1] == '\n' || s[L-1] == '\r')) s[--L] = 0;
    long long inv10 = modpow(10, MOD - 2);
    long long A1 = 0, A2 = 0, B1 = 0, B2 = 0, pw = 1;
    for(long long i = 0; i < L; i++){
        long long d = s[i] - '0';
        A1 = (A1 + d) % MOD;
        A2 = (A2 + d * ((i + 1) % MOD)) % MOD;
        B1 = (B1 + d * pw) % MOD;
        B2 = (B2 + mul(d * ((i + 1) % MOD) % MOD, pw)) % MOD;
        pw = mul(pw, inv10);
    }
    long long r = modpow(10, L);
    long long Km = ((K % MOD) + MOD) % MOD;
    long long G0, G1;
    if(r == 1){
        G0 = Km;
        long long S1 = mul(Km, (Km + 1) % MOD) * modpow(2, MOD - 2) % MOD;
        G1 = (mul(Km, G0) - S1 + MOD) % MOD;
    } else {
        long long rK = modpow(r, K);
        G0 = mul(mul(r, (rK - 1 + MOD) % MOD), modpow((r - 1 + MOD) % MOD, MOD - 2));
        long long rK1 = mul(rK, r);
        long long rK2 = mul(rK1, r);
        long long num = (r - mul((Km + 1) % MOD, rK1) + mul(Km, rK2)) % MOD;
        if(num < 0) num += MOD;
        long long den = mul((1 - r + MOD) % MOD, (1 - r + MOD) % MOD);
        long long S1 = mul(num, modpow(den, MOD - 2));
        G1 = (mul(Km, G0) - S1 + MOD) % MOD;
    }
    long long first = (mul(B2, G0) + mul(mul(L % MOD, B1), G1)) % MOD;
    long long second = (mul(Km, A2)
        + mul(mul(mul(L % MOD, A1), Km),
              mul((Km - 1 + MOD) % MOD, modpow(2, MOD - 2)))) % MOD;
    long long ans = (first - second + MOD) % MOD;
    ans = mul(ans, modpow(9, MOD - 2));
    printf("%lld\n", ans);
    return 0;
}
"""


def prime_concat(n):
    """String formed by concatenating the first n primes."""
    if n < 6:
        bound = 16
    else:
        bound = int(n * (math.log(n) + math.log(math.log(n)))) + 10
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(bound**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((bound - i * i) // i + 1)
    primes = np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8))[:n]
    return "".join(map(str, primes.tolist()))


def substring_sum_repeated(block, k):
    """S(block repeated k times) modulo 10^9+7."""
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "sub.c")
        binary = os.path.join(tmp, "sub")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output(
            [binary], input=f"{k}\n{block}\n", text=True
        )
    return int(output)


def solve():
    return substring_sum_repeated(prime_concat(10**6), 10**12)


if __name__ == "__main__":
    print(solve())

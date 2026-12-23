"""Problem 659: Largest prime dividing two successive terms of n^2 + k^2.
https://projecteuler.net/problem=659
Approach: A prime dividing two successive terms divides their difference
2n+1 and hence 4k^2+1; conversely every prime divisor of 4k^2+1 occurs.
So P(k) is the largest prime factor of 4k^2+1.  Such primes are 1 mod 4;
for each one up to 2*10^7, the two residue classes of k with p | 4k^2+1
are found from a square root of -1 modulo p and sieved out of an array of
the values 4k^2+1, leaving the largest prime factor.  A compiled helper
does the sieve and sums modulo 10^18.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
typedef unsigned long long ull;
static ll modpow(ll a, ll e, ll mod){
    ll r = 1;
    while(e){
        if(e & 1) r = (__int128)r * a % mod;
        a = (__int128)a * a % mod;
        e >>= 1;
    }
    return r;
}
int main(int argc, char **argv){
    int K = atoi(argv[1]);
    int LIM = 2 * K;                    /* primes up to sqrt(4K^2+1) */
    unsigned char *comp = calloc(LIM + 1, 1);
    int *primes = malloc(2000000 * sizeof(int));
    int np = 0;
    for(int i = 2; i <= LIM; i++){
        if(!comp[i]) primes[np++] = i;
        for(int j = 0; j < np; j++){
            ll v = (ll)i * primes[j];
            if(v > LIM) break;
            comp[v] = 1;
            if(i % primes[j] == 0) break;
        }
    }
    ull *value = malloc((K + 1) * sizeof(ull));
    int *largest = calloc(K + 1, sizeof(int));
    for(int k = 1; k <= K; k++) value[k] = 4ULL * k * k + 1;
    for(int i = 0; i < np; i++){
        int p = primes[i];
        if(p % 4 != 1) continue;
        /* sqrt(-1) mod p: a^((p-1)/4) for a quadratic non-residue a. */
        ll root = 0;
        for(ll a = 2; ; a++){
            if(modpow(a, (p - 1) / 2, p) == p - 1){
                root = modpow(a, (p - 1) / 4, p);
                break;
            }
        }
        ll inv2 = (p + 1) / 2;
        ll residues[2];
        residues[0] = root * inv2 % p;
        residues[1] = (p - residues[0]) % p;
        for(int t = 0; t < 2; t++){
            ll start = residues[t];
            if(start == 0) start = p;
            for(ll k = start; k <= K; k += p){
                while(value[k] % (ull)p == 0){
                    value[k] /= (ull)p;
                    largest[k] = p;
                }
            }
        }
    }
    const ull MOD = 1000000000000000000ULL;
    __int128 total = 0;
    for(int k = 1; k <= K; k++){
        ull p = value[k] > 1 ? value[k] : (ull)largest[k];
        total += p;
        if(total >= (__int128)4e36) total %= MOD;
    }
    printf("%llu\n", (ull)(total % MOD));
    return 0;
}
"""


def solve(k=10_000_000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "largest_prime.c")
        binary = os.path.join(tmp, "largest_prime")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(k)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())

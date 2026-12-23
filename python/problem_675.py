"""Problem 675: Sum over i of the divisor sum of 2^omega(d) for d dividing i!.
https://projecteuler.net/problem=675
Approach: For n = product p^e, the divisor sum factors as product over p
of (1 + 2e).  Passing from (i-1)! to i! only changes the factors for
primes dividing i, by the ratio (1 + 2e_new)/(1 + 2e_old).  A compiled
helper sieves smallest prime factors up to 10^7, maintains the exponents
and the running product modulo 1,000,000,087 with precomputed inverses,
and accumulates the sum.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
const ll MOD = 1000000087LL;
int main(int argc, char **argv){
    int N = atoi(argv[1]);
    int *spf = calloc(N + 1, sizeof(int));
    int *primes = malloc(700000 * sizeof(int));
    int np = 0;
    for(int i = 2; i <= N; i++){
        if(!spf[i]){ spf[i] = i; primes[np++] = i; }
        for(int j = 0; j < np; j++){
            ll v = (ll)i * primes[j];
            if(v > N) break;
            spf[v] = primes[j];
            if(primes[j] == spf[i]) break;
        }
    }
    int *exponent = calloc(N + 1, sizeof(int));
    int max_inv = 2 * N + 2;
    int *inv = malloc((max_inv + 1) * sizeof(int));
    inv[1] = 1;
    for(int i = 2; i <= max_inv; i++)
        inv[i] = MOD - (MOD / i) * inv[MOD % i] % MOD;
    ll current = 1;   /* S(1!) */
    ll total = 0;
    for(int i = 2; i <= N; i++){
        int x = i;
        while(x > 1){
            int p = spf[x];
            int a = 0;
            while(x % p == 0){ x /= p; a++; }
            int old_e = exponent[p];
            int new_e = old_e + a;
            exponent[p] = new_e;
            current = current * (1 + 2 * new_e) % MOD * inv[1 + 2 * old_e] % MOD;
        }
        total += current;
        if(total >= (1LL << 62)) total %= MOD;
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def solve(n=10_000_000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "omega.c")
        binary = os.path.join(tmp, "omega")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())

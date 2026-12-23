"""Problem 668: Square-root-smooth numbers up to 10^10.
https://projecteuler.net/problem=668
Approach: A number fails to be square-root-smooth exactly when it is p*m
with p prime and 1 <= m <= p (p its largest prime factor).  Counting those
pairs gives a sum over primes up to 10^5 plus, after swapping the order of
summation, prime counts pi(10^10/m) for m < 10^5.  A Min_25 sieve in a
compiled helper evaluates pi at all distinct quotients of 10^10.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
int main(int argc, char **argv){
    ll N = atoll(argv[1]);
    ll sq = sqrtl((long double)N);
    while((sq + 1) * (sq + 1) <= N) sq++;
    while(sq * sq > N) sq--;
    /* Distinct values of floor(N / i), ascending. */
    int cap = 2 * (int)sq + 2;
    ll *vals = malloc(cap * sizeof(ll));
    int nv = 0;
    for(ll i = 1; i <= N; ){
        ll q = N / i;
        vals[nv++] = q;
        i = N / q + 1;
    }
    /* vals currently descending; reverse to ascending. */
    for(int i = 0, j = nv - 1; i < j; i++, j--){
        ll t = vals[i]; vals[i] = vals[j]; vals[j] = t;
    }
    ll *cnt = malloc(nv * sizeof(ll));   /* pi approximation, Min_25 */
    for(int i = 0; i < nv; i++) cnt[i] = vals[i] - 1;
    /* Index of value v: small values at v-1, large values from the end. */
    #define IDX(v) ((v) <= sq ? (int)((v) - 1) : nv - (int)(N / (v)))
    unsigned char *comp = calloc(sq + 1, 1);
    for(ll p = 2; p <= sq; p++){
        if(comp[p]) continue;
        if(p * p <= sq) for(ll j = p * p; j <= sq; j += p) comp[j] = 1;
        ll pi_p_1 = cnt[IDX(p - 1)];
        for(int i = nv - 1; i >= 0; i--){
            ll v = vals[i];
            if(v < p * p) break;
            cnt[i] -= cnt[IDX(v / p)] - pi_p_1;
        }
    }
    ll pi_sq = cnt[IDX(sq)];
    __int128 bad = 0;
    for(ll p = 2; p <= sq; p++) if(!comp[p]) bad += p;
    for(ll m = 1; m < sq; m++){
        bad += cnt[IDX(N / m)] - pi_sq;
    }
    ll answer = N - (ll)bad;
    printf("%lld\n", answer);
    return 0;
}
"""


def solve(n=10_000_000_000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "smooth.c")
        binary = os.path.join(tmp, "smooth")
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

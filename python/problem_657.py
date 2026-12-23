"""Problem 657: Incomplete words over an alphabet of 10^7 letters, length up to 10^12.
https://projecteuler.net/problem=657
Approach: Inclusion-exclusion over the set of missing letters gives
I(alpha, n) = sum_r (-1)^(alpha-r+1) C(alpha, r) (r^(n+1)-1)/(r-1),
summed over r = 0..alpha-1 (with the r = 0, 1 terms read as 1 and n+1).
A compiled helper evaluates the 10^7 terms modulo 1,000,000,007 in
parallel, using factorials for the binomial coefficients.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
const ll MOD = 1000000007LL;
static ll modpow(ll a, ll e){
    ll r = 1;
    while(e){
        if(e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
int main(int argc, char **argv){
    ll alpha = atoll(argv[1]);
    ll n = atoll(argv[2]);
    int A = (int)alpha;
    int *fact = malloc((A + 1) * sizeof(int));
    int *invfact = malloc((A + 1) * sizeof(int));
    int *inv = malloc((A + 2) * sizeof(int));
    fact[0] = 1;
    for(int i = 1; i <= A; i++) fact[i] = (ll)fact[i-1] * i % MOD;
    invfact[A] = (int)modpow(fact[A], MOD - 2);
    for(int i = A; i > 0; i--) invfact[i-1] = (ll)invfact[i] * i % MOD;
    inv[1] = 1;
    for(int i = 2; i <= A + 1; i++) inv[i] = MOD - (MOD / i) * inv[MOD % i] % MOD;
    ll total = 0;
    #pragma omp parallel for reduction(+:total) schedule(static)
    for(int r = 0; r < A; r++){
        ll binom = (ll)fact[A] * invfact[r] % MOD * invfact[A - r] % MOD;
        ll g;
        if(r == 0) g = 1;
        else if(r == 1) g = (n + 1) % MOD;
        else g = (modpow(r, n + 1) - 1 + MOD) % MOD * inv[r - 1] % MOD;
        ll term = binom * g % MOD;
        if( (alpha - r + 1) & 1LL ) total -= term;
        else total += term;
    }
    total %= MOD;
    if(total < 0) total += MOD;
    printf("%lld\n", total);
    return 0;
}
"""


def solve(alpha=10**7, n=10**12):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "incomplete.c")
        binary = os.path.join(tmp, "incomplete")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        output = subprocess.check_output([binary, str(alpha), str(n)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())

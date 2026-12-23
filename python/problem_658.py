"""Problem 658: Sum of incomplete-word counts over alphabet sizes up to 10^7.
https://projecteuler.net/problem=658
Approach: Swapping the inclusion-exclusion sum over alphabet size gives
S(k, n) = sum_r A(k, r) (r^(n+1)-1)/(r-1), where the coefficients A(k, r)
are extracted from sum_alpha [x^alpha + (-1)^(alpha+1) (1-x)^alpha]:
for r >= 1, A(k, r) = 1 - 2^(-r-1) - (-1)^k B_r with
(2 - x) sum B_r x^r = (1 - x)^(k+1), so B_r follows a two-term recurrence
involving C(k+1, r).  A compiled helper builds the coefficients and
evaluates the sum modulo 1,000,000,007 in parallel.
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
    ll k = atoll(argv[1]);
    ll n = atoll(argv[2]);
    int K = (int)k;
    int *inv = malloc((K + 3) * sizeof(int));
    int *coeff = malloc(K * sizeof(int));
    inv[1] = 1;
    for(int i = 2; i <= K + 2; i++) inv[i] = MOD - (MOD / i) * inv[MOD % i] % MOD;
    ll binom = 1;              /* C(k+1, 0) */
    ll b = 0;                  /* B_{r-1}, starting with B_{-1} = 0 */
    ll pow_inv2 = inv[2];      /* 2^(-r-1) for r = 0 */
    ll sign_k = (k & 1LL) ? MOD - 1 : 1;   /* (-1)^k */
    for(int r = 0; r < K; r++){
        if(r > 0) binom = binom * ((k + 2 - r) % MOD) % MOD * inv[r] % MOD;
        ll signed_binom = (r & 1) ? (MOD - binom) : binom;
        b = (b + signed_binom) % MOD * inv[2] % MOD;   /* B_r */
        ll a;
        if(r == 0) a = (inv[2] - sign_k * inv[2]) % MOD;
        else a = (1 - pow_inv2 - sign_k * b) % MOD;
        coeff[r] = (int)((a + MOD) % MOD);
        pow_inv2 = pow_inv2 * inv[2] % MOD;
    }
    ll total = 0;
    #pragma omp parallel for reduction(+:total) schedule(static)
    for(int r = 0; r < K; r++){
        if(!coeff[r]) continue;
        ll g;
        if(r == 0) g = 1;
        else if(r == 1) g = (n + 1) % MOD;
        else g = (modpow(r, n + 1) - 1 + MOD) % MOD * inv[r - 1] % MOD;
        total += (ll)coeff[r] * g % MOD;
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def solve(k=10**7, n=10**12):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "incomplete2.c")
        binary = os.path.join(tmp, "incomplete2")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        output = subprocess.check_output([binary, str(k), str(n)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())

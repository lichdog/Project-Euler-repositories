"""Window into a Matrix.

A(10^8,10^16) modulo 1,000,000,007, where A(k,n) counts 2 x n binary
matrices in which every contiguous 2 x k window sums to k.

Approach: column sums must be k-periodic with period sum k.  If a
period has t zero columns, t two columns and k-2t one columns, there
are k!/(t! t! (k-2t)!) such patterns and each one-column has 2
orientations repeated n/k=10^8 times, giving
    A = sum_t k!/(t! t! (k-2t)!) * b^(k-2t),  b = 2^(10^8).
The terms satisfy T_{t+1}/T_t = (k-2t)(k-2t-1)/((t+1)^2 b^2); a C
helper sums the 5*10^7 terms with batched modular inverses.  It
reproduces A(3,9)=560 and A(4,20)=1060870.

Answer: 259158998
https://projecteuler.net/problem=743
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static ll modpow(ll a, ll e){ ll r=1; a%=MOD; while(e){ if(e&1)r=r*a%MOD; a=a*a%MOD; e>>=1;} return r; }
static ll A_of(ll k, ll repeat){
    ll b = modpow(2, repeat);
    ll inv_b2 = modpow(b*b%MOD, MOD-2);
    ll term = modpow(b, k);
    ll sum = term;
    ll tmax = k/2;
    const ll B = 1<<20;
    ll *den = malloc(sizeof(ll)*B);
    ll *pref = malloc(sizeof(ll)*B);
    ll *invd = malloc(sizeof(ll)*B);
    ll t = 0;
    while(t < tmax){
        ll cnt = tmax - t; if(cnt > B) cnt = B;
        for(ll i=0;i<cnt;i++){
            ll tt = t+i;
            den[i] = (tt+1)%MOD * ((tt+1)%MOD) % MOD;
            pref[i] = den[i] * (i?pref[i-1]:1) % MOD;
        }
        ll inv_total = modpow(pref[cnt-1], MOD-2);
        for(ll i=cnt-1;i>=0;i--){
            invd[i] = inv_total * (i?pref[i-1]:1) % MOD;
            inv_total = inv_total * den[i] % MOD;
        }
        for(ll i=0;i<cnt;i++){
            ll tt = t+i;
            term = term * ((k-2*tt)%MOD) % MOD * ((k-2*tt-1)%MOD) % MOD;
            term = term * invd[i] % MOD * inv_b2 % MOD;
            sum += term; if(sum >= (1LL<<60)) sum %= MOD;
        }
        t += cnt;
    }
    free(den);free(pref);free(invd);
    return sum % MOD;
}
int main(void){
    if(A_of(3,3)!=560) return 1;
    if(A_of(4,5)!=1060870) return 1;
    printf("%lld\n", A_of(100000000LL, 100000000LL));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", src, "-o", exe], check=True)
        ans = int(subprocess.check_output([exe], text=True))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

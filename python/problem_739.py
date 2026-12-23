"""Summation of Summations.

f(10^8) modulo 1,000,000,007, where f(n) results from starting with
the Lucas-like sequence 1,3,4,7,11,... and repeatedly discarding the
first term and taking partial sums until one term remains.

Approach: with r=n-1, the final value is sum_{t=1}^r T_t L_{t+1},
where L is the Lucas sequence and
T_t = (t/r) C(2r-t-1, r-1).  The coefficients satisfy
T_r=1 and T_{t-1} = T_t (t-1)(2r-t) / (t(r-t+1)), so one backward
pass maintains T_t and the Lucas pair; denominators are inverted in
batches.  A C helper does the 10^8 steps; it reproduces f(8)=2663
and f(20) mod p = 742296999.

Answer: 711399016
https://projecteuler.net/problem=739
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static ll modpow(ll a, ll e){ ll r=1; while(e){ if(e&1)r=r*a%MOD; a=a*a%MOD; e>>=1;} return r; }
/* returns (F_n, F_{n+1}) */
static void fib_pair(ll n, ll *fn, ll *fn1){
    if(n==0){ *fn=0; *fn1=1; return; }
    ll a,b; fib_pair(n>>1,&a,&b);
    ll c = a * ((2*b%MOD - a + MOD)%MOD) % MOD;
    ll d = (a*a + b*b) % MOD;
    if((n&1)==0){ *fn=c; *fn1=d; }
    else { *fn=d; *fn1=(c+d)%MOD; }
}
static ll f_of(ll n){
    ll r=n-1;
    ll Fn,Fn1; fib_pair(n,&Fn,&Fn1);
    ll L_next = (2*Fn1 - Fn + MOD) % MOD;      /* L_n = L_{r+1} */
    ll L_cur  = (3*Fn - Fn1) % MOD;            /* L_{n-1} = L_r */
    if(L_cur<0) L_cur+=MOD;
    ll T=1;
    ll sum=0;
    const ll B=1<<20;
    ll *den=malloc(sizeof(ll)*B);
    ll *pref=malloc(sizeof(ll)*B);
    ll *invd=malloc(sizeof(ll)*B);
    ll hi=r;
    while(hi>=2){
        ll lo = hi-B+1; if(lo<2) lo=2;
        ll cnt = hi-lo+1;
        for(ll i=0;i<cnt;i++){
            ll t=lo+i;
            den[i] = (t%MOD) * ((r-t+1)%MOD) % MOD;
            pref[i] = den[i] * (i?pref[i-1]:1) % MOD;
        }
        ll inv_total = modpow(pref[cnt-1], MOD-2);
        for(ll i=cnt-1;i>=0;i--){
            invd[i] = inv_total * (i?pref[i-1]:1) % MOD;
            inv_total = inv_total * den[i] % MOD;
        }
        for(ll t=hi;t>=lo;t--){
            sum = (sum + T*L_next) % MOD;
            ll num = ((t-1)%MOD) * ((2*r-t)%MOD) % MOD;
            T = T * num % MOD * invd[t-lo] % MOD;
            ll L_prev = (L_next - L_cur + MOD) % MOD;
            L_next = L_cur; L_cur = L_prev;
        }
        hi = lo-1;
    }
    /* t = 1 term */
    sum = (sum + T*L_next) % MOD;
    free(den);free(pref);free(invd);
    return sum;
}
int main(void){
    if(f_of(8)!=2663) return 1;
    if(f_of(20)!=742296999) return 1;
    printf("%lld\n", f_of(100000000LL));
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

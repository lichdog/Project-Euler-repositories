"""Falling Bottles.

Sum modulo 1,000,000,033 of f(k) for k=1..10^4, where f(n) counts ways
to remove all bottles from a triangular stack of n layers, counting
collapse choices.

Approach: label bottles by (x,y), x,y>=0, x+y<n.  A vacancy moves to a
predecessor (x-1,y) or (x,y-1); this model reproduces f(1)=1, f(2)=6,
f(3)=1008.  Bottles are permanently removed in a linear-extension order
of the product poset, counted by the hook-length formula for the
staircase shape, and removing (x,y) with r=n-1-x-y can start from any
of 2^(r+1)-1 vacancy chains.  Hence
    f(n) = (n(n+1)/2)! * prod_{k=1}^n ((2^k-1)/(2k-1))^(n-k+1),
evaluated by the recurrence f(k)/f(k-1) = A_k * prod_{i=1}^k (T_{k-1}+i)
with A_k = prod_{j<=k} (2^j-1)/(2j-1), in a C helper.

Answer: 578040951
https://projecteuler.net/problem=726
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
typedef long long ll;
static const ll MOD = 1000000033LL;
static ll modpow(ll a, ll e){ ll r=1; while(e){ if(e&1) r=r*a%MOD; a=a*a%MOD; e>>=1; } return r; }
int main(void){
    const int N = 10000;
    ll f = 1;          /* f(1) */
    ll sum = 1;
    ll A = 1;          /* A_k, updated each step */
    ll pow2 = 2;       /* 2^k */
    for(int k=2;k<=N;k++){
        pow2 = pow2*2%MOD;                     /* now 2^k for k>=2? fix below */
        /* recompute directly to avoid indexing mistakes */
        pow2 = modpow(2,k);
        A = A * ((pow2-1+MOD)%MOD) % MOD * modpow(2*k-1, MOD-2) % MOD;
        if(k==2){
            /* A_2 should include j=1 factor (2-1)/1 = 1, so A above is right */
        }
        ll Tprev = (ll)(k-1)*k/2;
        ll prod = 1;
        for(int i=1;i<=k;i++) prod = prod * ((Tprev+i)%MOD) % MOD;
        f = f * A % MOD * prod % MOD;
        if(k==2 && f!=6) return 1;
        if(k==3 && f!=1008) return 1;
        sum += f; if(sum>= (1LL<<60)) sum%=MOD;
    }
    printf("%lld\n", sum%MOD);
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

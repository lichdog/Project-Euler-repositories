"""A Bit of Prime.

T(10^6, 999983) modulo 1,000,000,007, where T(n,k) counts ordered
k-tuples of primes up to n whose bitwise OR is prime.

Approach: with 20-bit masks, let f(m) be the number of primes up to n
that are submasks of m (subset zeta transform of the prime indicator).
Mobius inversion over submasks gives, for each prime q, the number of
tuples with OR exactly q as sum_{m subset q} (-1)^(|q|-|m|) f(m)^k.
Swapping the sums introduces g(m) = sum over primes q that are
supermasks of m of (-1)^|q| (superset zeta transform), and
T = sum_m (-1)^|m| f(m)^k g(m).  A C helper evaluates this; it
reproduces T(5,2)=5, T(100,3)=3355 and T(1000,10) mod p = 2071632.

Answer: 557988060
https://projecteuler.net/problem=734
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static ll modpow(ll a, ll e){ ll r=1; a%=MOD; while(e){ if(e&1)r=r*a%MOD; a=a*a%MOD; e>>=1;} return r; }
static ll T_of(int n, ll k){
    int bits=0; while((1<<bits)<=n) bits++;
    int N=1<<bits;
    char *comp=calloc(n+1,1);
    int *f=calloc(N,sizeof(int));
    int *g=calloc(N,sizeof(int));
    for(int p=2;p<=n;p++) if(!comp[p]){
        if((ll)p*p<=n) for(int m=p*p;m<=n;m+=p) comp[m]=1;
        f[p]=1;
        g[p]= (__builtin_popcount(p)%2)? -1: 1;
    }
    /* subset zeta for f */
    for(int b=0;b<bits;b++)
        for(int mask=0;mask<N;mask++)
            if(mask&(1<<b)) f[mask]+=f[mask^(1<<b)];
    /* superset zeta for g */
    for(int b=0;b<bits;b++)
        for(int mask=0;mask<N;mask++)
            if(!(mask&(1<<b))) g[mask]+=g[mask|(1<<b)];
    ll total=0;
    for(int mask=0;mask<N;mask++){
        if(g[mask]==0||f[mask]==0) continue;
        ll term=modpow(f[mask],k);
        term=term*((g[mask]%MOD+MOD)%MOD)%MOD;
        if(__builtin_popcount(mask)%2) total-=term; else total+=term;
        total%=MOD;
    }
    free(comp);free(f);free(g);
    return (total%MOD+MOD)%MOD;
}
int main(void){
    if(T_of(5,2)!=5) return 1;
    if(T_of(100,3)!=3355) return 1;
    if(T_of(1000,10)!=2071632) return 1;
    printf("%lld\n", T_of(1000000,999983));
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

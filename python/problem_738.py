"""Counting Ordered Factorisations.

D(10^10,10^10) modulo 1,000,000,007, where D(N,K) sums, over n<=N and
k<=K, the number of factorisations n=x_1...x_k with
1<=x_1<=...<=x_k.

Approach: strip the factors equal to 1.  If A_p counts nondecreasing
sequences of p factors, each at least 2, with product at most N, then
a core of length p can be padded with ones to any length between p
and K, so D(N,K) = K + sum_p A_p (K-p+1), with p<=33 here.  A_p is
computed by the recursion C(L,m,p) = sum_{x=m}^{L^(1/p)} C(L/x,x,p-1)
with C(L,m,1)=L-m+1 and a direct loop for p=2, in C with the p values
in parallel.  It reproduces D(10,10)=153 and D(100,100)=35384.

Answer: 143091030
https://projecteuler.net/problem=738
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
typedef long long ll;
typedef unsigned long long ull;
typedef __int128 i128;
static const ll MOD = 1000000007LL;
static ll iroot(ll L, int p){
    ll r = (ll)pow((double)L, 1.0/p);
    if(r<1) r=1;
    while(1){
        i128 v=1; int over=0;
        for(int i=0;i<p;i++){ v*= (r+1); if(v>L){over=1;break;} }
        if(over) break;
        r++;
    }
    while(1){
        i128 v=1; int over=0;
        for(int i=0;i<p;i++){ v*=r; if(v>L){over=1;break;} }
        if(!over) break;
        r--;
    }
    return r;
}
static ull Crec(ll L, ll m, int p){
    if(p==1) return L>=m ? (ull)(L-m+1) : 0;
    if(p==2){
        ull s=0;
        ll ymax=(ll)sqrt((double)L);
        while((ymax+1)*(ymax+1)<=L) ymax++;
        while(ymax*ymax>L) ymax--;
        for(ll y=m;y<=ymax;y++) s += (ull)(L/y - y + 1);
        return s;
    }
    ll xmax=iroot(L,p);
    ull s=0;
    for(ll x=m;x<=xmax;x++) s += Crec(L/x,x,p-1);
    return s;
}
static ll D_of(ll N, ll K){
    int pmax=0;
    while((1LL<<(pmax+1))<=N && pmax<60) pmax++;
    ull *A=calloc(pmax+1,sizeof(ull));
    #pragma omp parallel for schedule(dynamic,1)
    for(int p=1;p<=pmax;p++) A[p]=Crec(N,2,p);
    i128 total=K;
    for(int p=1;p<=pmax;p++) total += (i128)A[p]*(K-p+1);
    free(A);
    return (ll)(total%MOD);
}
int main(void){
    if(D_of(10,10)!=153) return 1;
    if(D_of(100,100)!=35384) return 1;
    printf("%lld\n", D_of(10000000000LL,10000000000LL));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", "-fopenmp", src,
                        "-o", exe, "-lm"], check=True)
        ans = int(subprocess.check_output([exe], text=True))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

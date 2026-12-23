"""Divisors of 2n^2.

F(10^12), where F(N) sums over n<=N the number of divisors of 2n^2
that are at most n.

Approach: swap the summation over divisors d.  If g(d) is the least m
with d dividing 2m^2, then d contributes floor(N/g(d)) - d/g(d) + 1.
Writing d = x^2 * s * 2^eps with s odd and squarefree and eps in
{0,1} gives g(d) = x*s and d/g(d) = x*2^eps, so
    F(N) = sum_{x,eps} sum_{odd squarefree s <= N/(2^eps x^2)}
               (floor(N/(x s)) - 2^eps x + 1).
For x>=1000 the inner sum is evaluated directly over the odd
squarefree s up to 10^6 (using reciprocal multiplication for the
divisions); for x<1000 it is evaluated by Mobius inversion over odd
d, reducing to sums of floor(K/t) over odd t, done by quotient
grouping.  A C helper with OpenMP does the work; it reproduces
F(15)=63 and F(1000)=15066.

Answer: 174848216767932
https://projecteuler.net/problem=735
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef long long ll;
typedef unsigned long long ull;
typedef __int128 i128;
static int *mu;
static int *slist;
static int *qcount;
static double *inv_s;
static i128 H(ll K, ll T){
    if(T<=0 || K<=0) return 0;
    if(T>K) T=K;
    i128 sum=0;
    ll l=1;
    while(l<=T){
        ll q=K/l;
        ll r=K/q;
        if(r>T) r=T;
        ll odd_count=(r+1)/2 - l/2;
        sum += (i128)q*odd_count;
        l=r+1;
    }
    return sum;
}
static ull F_of(ll N){
    const ll X0=1000;
    ull total=0;
    ll xmax=(ll)sqrt((double)N);
    while((xmax+1)*(xmax+1)<=N) xmax++;
    while(xmax*xmax>N) xmax--;
    ll small_max=X0-1; if(small_max>xmax) small_max=xmax;
    #pragma omp parallel reduction(+:total)
    {
        #pragma omp for schedule(dynamic,1)
        for(ll x=1;x<=small_max;x++){
            i128 contrib=0;
            for(int eps=0;eps<2;eps++){
                ll M=N/((eps?2:1)*x*x);
                i128 S=0;
                ll Q=0;
                for(ll d=1;d*d<=M;d+=2){
                    if(mu[d]==0) continue;
                    ll d2=d*d;
                    S += mu[d]*H(N/(x*d2), M/d2);
                    Q += mu[d]*((M/d2+1)/2);
                }
                contrib += S + Q*(1-(eps?2*x:x));
            }
            total += (ull)contrib;
        }
        #pragma omp for schedule(dynamic,16)
        for(ll x=X0;x<=xmax;x++){
            ll K=N/x;
            i128 contrib=0;
            for(int eps=0;eps<2;eps++){
                ll M=N/((eps?2:1)*x*x);
                int cnt=qcount[M];
                i128 S=0;
                for(int i=0;i<cnt;i++){
                    int s=slist[i];
                    ll q=(ll)(K*inv_s[i]);
                    while((q+1)*(ll)s<=K) q++;
                    while(q*(ll)s>K) q--;
                    S+=q;
                }
                contrib += S + (i128)cnt*(1-(eps?2*x:x));
            }
            total += (ull)contrib;
        }
    }
    return total;
}
int main(void){
    const int M=1000000;
    mu=malloc(sizeof(int)*(M+1));
    int *primes=malloc(sizeof(int)*(M/10));
    char *comp=calloc(M+1,1);
    mu[1]=1;
    int pc=0;
    for(int i=2;i<=M;i++){
        if(!comp[i]){ primes[pc++]=i; mu[i]=-1; }
        for(int j=0;j<pc;j++){
            ll v=(ll)i*primes[j];
            if(v>M) break;
            comp[v]=1;
            if(i%primes[j]==0){ mu[v]=0; break; }
            mu[v]=-mu[i];
        }
    }
    slist=malloc(sizeof(int)*M);
    inv_s=malloc(sizeof(double)*M);
    qcount=malloc(sizeof(int)*(M+1));
    int scount=0, cnt=0;
    for(int i=0;i<=M;i++){
        if(i>=1 && (i&1) && mu[i]!=0){
            slist[scount]=i; inv_s[scount]=1.0/i; scount++; cnt++;
        }
        qcount[i]=cnt;
    }
    if(F_of(15)!=63ULL) return 1;
    if(F_of(1000)!=15066ULL) return 1;
    printf("%llu\n", F_of(1000000000000LL));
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

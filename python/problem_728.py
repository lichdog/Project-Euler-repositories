"""Circle of Coins.

Sum modulo 1,000,000,007 of F(n,k) over 1<=k<=n<=10^7, where F(n,k)
counts solvable states of n coins in a circle when a move flips k
consecutive coins.

Approach: F(n,k) = 2^rank of the circulant interval matrix over GF(2),
and the rank is n - deg gcd(1+x+...+x^(k-1), x^n+1).  The gcd degree is
gcd(n,k) when v2(k)>v2(n) and gcd(n,k)-1 otherwise.  Writing n=g*n',
k=g*k' with coprime n',k', the exponent is lowered only when n' is odd
and k' is even, which happens for phi(n')/2 values of k'.  Summing over
g and n' gives a double sum involving phi, evaluated in C with a linear
sieve and OpenMP.  It reproduces S(3)=22, S(10)=10444 and
S(1000) mod 1,000,000,007 = 853837042.

Answer: 709874991
https://projecteuler.net/problem=728
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static int *phi;
static int *pow2mod;
static ll S_of(int N){
    ll total = 0;
    #pragma omp parallel reduction(+:total)
    {
        ll local = 0;
        #pragma omp for schedule(dynamic, 64)
        for(int g=1; g<=N; g++){
            int nmax = N / g;
            for(int np=1; np<=nmax; np++){
                int e = g*(np-1) + 1;
                local += (ll)phi[np] * pow2mod[e] % MOD;
                if(np > 1 && (np & 1)){
                    int e2 = g*(np-1);
                    local -= (ll)(phi[np]/2) * pow2mod[e2] % MOD;
                }
                if(local > (1LL<<60) || local < -(1LL<<60)) local %= MOD;
            }
        }
        total = local % MOD;
    }
    return (total % MOD + MOD) % MOD;
}
int main(void){
    const int N = 10000000;
    phi = malloc(sizeof(int)*(N+1));
    int *primes = malloc(sizeof(int)*(N/10));
    char *comp = calloc(N+1,1);
    phi[0]=0; phi[1]=1;
    int pc=0;
    for(int i=2;i<=N;i++){
        if(!comp[i]){ primes[pc++]=i; phi[i]=i-1; }
        for(int j=0;j<pc;j++){
            long long v=(long long)i*primes[j];
            if(v>N) break;
            comp[v]=1;
            if(i%primes[j]==0){ phi[v]=phi[i]*primes[j]; break; }
            phi[v]=phi[i]*(primes[j]-1);
        }
    }
    pow2mod = malloc(sizeof(int)*(N+2));
    pow2mod[0]=1;
    for(int i=1;i<=N+1;i++){ int v=pow2mod[i-1]*2; if(v>=MOD)v-=MOD; pow2mod[i]=v; }
    if(S_of(3)!=22) return 1;
    if(S_of(10)!=10444) return 1;
    if(S_of(1000)!=853837042LL) return 1;
    printf("%lld\n", S_of(N));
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
                        "-o", exe], check=True)
        ans = int(subprocess.check_output([exe], text=True))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

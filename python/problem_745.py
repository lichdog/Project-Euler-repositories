"""Sum of Squares II.

S(10^14) modulo 1,000,000,007, where S(N) sums over n<=N the largest
perfect square dividing n.

Approach: writing n = s d^2 with s squarefree, the largest square
divisor is d^2.  Mobius inversion over the squarefree part gives
    S(N) = sum_{m<=sqrt(N)} J_2(m) floor(N/m^2),
where J_2(m) = m^2 prod_{p|m} (1-1/p^2) is the Jordan totient.
A linear sieve in C computes J_2 up to 10^7 exactly in 64-bit
integers.  It reproduces S(10)=24 and S(100)=767.

Answer: 94586478
https://projecteuler.net/problem=745
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
typedef unsigned long long ull;
typedef __int128 i128;
static const ll MOD = 1000000007LL;
static ull *J2;
static ll S_of(ll N){
    ll mmax=1;
    while((mmax+1)*(mmax+1)<=N) mmax++;
    i128 total=0;
    for(ll m=1;m<=mmax;m++){
        ll q = N/(m*m);
        total += (i128)(J2[m]%MOD) * (q%MOD);
        if(total > (i128)1<<110) total %= MOD;
    }
    return (ll)(total%MOD);
}
int main(void){
    const int M=10000000;
    J2=malloc(sizeof(ull)*(M+1));
    int *primes=malloc(sizeof(int)*(M/10));
    char *comp=calloc(M+1,1);
    J2[0]=0; J2[1]=1;
    int pc=0;
    for(int i=2;i<=M;i++){
        if(!comp[i]){ primes[pc++]=i; J2[i]=(ull)i*i-1; }
        for(int j=0;j<pc;j++){
            ll v=(ll)i*primes[j];
            if(v>M) break;
            comp[v]=1;
            if(i%primes[j]==0){ J2[v]=J2[i]*(ull)primes[j]*primes[j]; break; }
            J2[v]=J2[i]*((ull)primes[j]*primes[j]-1);
        }
    }
    if(S_of(10)!=24) return 1;
    if(S_of(100)!=767) return 1;
    printf("%lld\n", S_of(100000000000000LL));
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

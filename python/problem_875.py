"""Project Euler 875: Quadruple Congruence.
https://projecteuler.net/problem=875

Summary: sum of quadruple-congruence solution counts up to 12345678,
modulo 1001961001.
Approach: q(n) is multiplicative by the Chinese remainder theorem.  For a
prime power, Parseval applied to the distribution of sums of four squares
gives q(p^e) from Gauss-sum magnitudes: for odd p,
q(p^e)=p^(7e)+(p-1)*sum_{v<e} p^(4e+3v-1); for 2^e it is 128 when e=1 and
2^(7e)+sum_{v<=e-2} 2^(4e+3v+3) when e>=2.  A C helper sieves smallest
prime factors to 12345678 and accumulates q(n) modulo 1001961001,
reproducing q(4)=18432 and Q(10)=18573381.
Answer: 79645946
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
const ll MOD=1001961001LL;
ll modpow_ll(ll a,ll e){
 ll r=1;a%=MOD;
 while(e){if(e&1)r=r*a%MOD;a=a*a%MOD;e>>=1;}
 return r;
}
ll q_pp(int p,int e){
 if(p==2){
   if(e==1)return 128;
   ll ans=modpow_ll(2,7LL*e);
   for(int v=0;v<=e-2;v++)
     ans=(ans+modpow_ll(2,4LL*e+3LL*v+3))%MOD;
   return ans;
 }
 ll ans=modpow_ll(p,7LL*e);
 for(int v=0;v<e;v++)
   ans=(ans+(p-1)*modpow_ll(p,4LL*e+3LL*v-1))%MOD;
 return ans;
}
int main(int argc,char**argv){
 int N=atoi(argv[1]);
 int *spf=malloc((N+1)*sizeof(int));
 int *primes=malloc((N+1)*sizeof(int));int npr=0;
 for(int i=2;i<=N;i++){
   if(!spf[i]){spf[i]=i;primes[npr++]=i;}
   for(int j=0;j<npr;j++){
     long long v=1LL*i*primes[j];if(v>N)break;
     spf[v]=primes[j];
     if(primes[j]==spf[i])break;
   }
 }
 spf[1]=1;
 int *qval=malloc((N+1)*sizeof(int));
 int *cache=malloc((N+1)*sizeof(int));
 for(int i=0;i<=N;i++)cache[i]=-1;
 qval[1]=1;ll ans=1;
 for(int n=2;n<=N;n++){
   int p=spf[n],x=n,e=0,pp=1;
   while(x%p==0){x/=p;e++;pp*=p;}
   if(cache[pp]<0)cache[pp]=(int)q_pp(p,e);
   qval[n]=(ll)qval[x]*cache[pp]%MOD;
   ans+=qval[n];
   if(ans>=(1LL<<60))ans%=MOD;
 }
 printf("%lld\n",ans%MOD);
}
"""


def run_c(args):
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "sol.c"
        exe = Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.run([str(exe), *args], check=True,
                             capture_output=True, text=True)
    return out.stdout.strip()


def solve():
    assert run_c(["10"]) == "18573381"
    ans = int(run_c(["12345678"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

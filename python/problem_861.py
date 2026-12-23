"""Project Euler 861: Products of Bi-Unitary Divisors.
https://projecteuler.net/problem=861

Summary: count n<=10^12 whose bi-unitary divisor product is n^k, 2<=k<=10.
Approach: for n=prod p^e, a divisor is bi-unitary iff no exponent equals e/2
for even e.  Hence the number B(n) of bi-unitary divisors is
prod 2*ceil(e/2), and by symmetry their product is n^(B(n)/2); we need
B(n) in {4,6,...,20}.  A C helper counts such n by DFS over the first prime
factors (at most four, since B>=2^omega), counting the last prime factor
with a Min_25 prime-counting sieve for pi(10^12/m).  It reproduces
Q_2(10^2)=51 and Q_6(10^6)=6189 in the corresponding single-B variants
checked during development; the shipped program counts the union directly.
Answer: 672623540591
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll;
ll N; int S;
int *primes; int nprimes;
int *pi_small; ll *pi_large;
ll pi_of(ll x){ return x<=S ? pi_small[x] : pi_large[N/x]; }
int targetB(int b){ return b>=4 && b<=20 && (b%2==0); }
ll ans=0;
ll iroot(ll x,int e){
 if(e==2){ ll r=sqrt((double)x);
   while((__int128)(r+1)*(r+1)<=x)r++;
   while((__int128)r*r>x)r--;
   return r; }
 ll r=pow((double)x,1.0/e);
 while(pow((double)(r+1),e)<=x)r++;
 while(pow((double)r,e)>x)r--;
 return r;
}
void dfs(int start,ll cur,int B,int omega,ll last){
 for(int e=1;;e++){
   int b=2*((e+1)/2);
   if(B*b>20)break;
   ll bound=(e==1)?N/cur:iroot(N/cur,e);
   if(bound<=last && e>=2)break;
   if(bound>last && targetB(B*b))
     ans += ((e==1 && cur<=S)?pi_large[cur]:pi_of(bound)) - pi_small[last];
 }
 if(omega>=3)return;
 for(int i=start;i<nprimes;i++){
   ll p=primes[i];
   if((__int128)cur*p*p>=N)break;
   ll p_pow=p;
   for(int e=1;;e++){
     int b=2*((e+1)/2);
     if(B*b*2>20)break;
     __int128 newcur=(__int128)cur*p_pow;
     if(newcur*p>=N)break;
     dfs(i+1,(ll)newcur,B*b,omega+1,p);
     if(p_pow>N/(cur*p))break;
     p_pow*=p;
   }
 }
}
int main(int argc,char**argv){
 N=atoll(argv[1]);
 S=sqrt((double)N);
 while((ll)(S+1)*(S+1)<=N)S++;
 while((ll)S*S>N)S--;
 char *comp=calloc(S+1,1);
 primes=malloc((S+1)*sizeof(int));nprimes=0;
 for(int i=2;i<=S;i++)if(!comp[i]){
   primes[nprimes++]=i;
   if((ll)i*i<=S)for(ll j=1LL*i;j<=S;j+=i)comp[j]=1;
 }
 pi_small=malloc((S+1)*sizeof(int));
 for(int i=0;i<=S;i++)pi_small[i]=i-1;
 pi_large=malloc((S+1)*sizeof(ll));
 for(int i=1;i<=S;i++)pi_large[i]=N/i-1;
 for(int pi=0;pi<nprimes;pi++){
   ll p=primes[pi],p2=p*p;
   if(p2>N)break;
   ll lim=N/p2;if(lim>S)lim=S;
   ll pi_p_1=pi_small[p-1];
   for(ll i=1;i<=lim;i++){
     ll x=N/(i*p);
     ll pix=(x<=S)?pi_small[x]:pi_large[N/x];
     pi_large[i]-=pix-pi_p_1;
   }
   for(ll v=S;v>=p2;v--)pi_small[v]-=pi_small[v/p]-pi_p_1;
 }
 pi_small[0]=0;if(S>=1)pi_small[1]=0;
 dfs(0,1,1,0,1);
 printf("%lld\n",ans);
}
"""


def run_c(args):
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "sol.c"
        exe = Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src), "-lm"],
                       check=True)
        out = subprocess.run([str(exe), *args], check=True,
                             capture_output=True, text=True)
    return out.stdout.strip()


def solve():
    ans = int(run_c(["1000000000000"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Sum over pairs of total prime-exponent differences, modulo 1,000,000,007.

https://projecteuler.net/problem=712

The sum separates over primes.  For p <= sqrt(N) the distribution of
v_p(n) for n <= N is obtained from floor(N/p^k), and its contribution
is computed from cumulative counts.  For p > sqrt(N), v_p is 0 or 1
with q = floor(N/p) ones, contributing 2q(N-q); grouping these
primes by q needs pi(N/q) for all q, supplied by a Min_25 prime
counting sieve over the distinct values of floor(N/i).  A C helper
accumulates the exact total in 128 bits.

Answer: 413876461
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll; typedef __int128 i128;
int main(int argc,char**argv){
 ll N=atoll(argv[1]);
 int lim=sqrtl((long double)N); while((ll)(lim+1)*(lim+1)<=N)lim++; while((ll)lim*lim>N)lim--;
 // vals distinct N/i ascending
 ll *vals=malloc((2*lim+5)*sizeof(ll)); int m=0;
 for(int i=1;i<=lim;i++)vals[m++]=i;
 for(int i=lim;i>=1;i--){ll v=N/i; if(v>lim)vals[m++]=v;}
 int *id1=malloc((lim+1)*sizeof(int)); int *id2=malloc((lim+1)*sizeof(int));
 for(int i=0;i<m;i++){ll v=vals[i]; if(v<=lim)id1[v]=i; else id2[N/v]=i;}
 ll *S=malloc(m*sizeof(ll));
 for(int i=0;i<m;i++)S[i]=vals[i]-1;
 unsigned char *comp=calloc(lim+1,1); int *primes=malloc((lim/10+1000)*sizeof(int)); int np=0;
 for(int i=2;i<=lim;i++){if(!comp[i])primes[np++]=i; if((ll)i*i<=lim)for(ll j=1LL*i*i;j<=lim;j+=i)comp[j]=1;}
 for(int pi=0;pi<np;pi++){
   ll p=primes[pi]; ll p2=p*p; if(p2>N)break;
   ll Sp=S[id1[p-1]];
   for(int i=m-1;i>=0;i--){
     ll v=vals[i]; if(v<p2)break;
     ll vp=v/p; int idx=(vp<=lim?id1[vp]:id2[N/vp]);
     S[i]-=S[idx]-Sp;
   }
 }
 // S[idx] = pi(vals[idx])
 i128 total=0;
 // small primes p<=lim
 for(int pi=0;pi<np;pi++){
   ll p=primes[pi];
   ll cnt_before=0; i128 sum_before=0;
   // k=0
   ll cnt0=N-N/p;
   cnt_before=cnt0;
   int k=1;
   for(ll powp=p;;){
     ll hi=N/powp;
     ll lo=(powp>N/p)?0:N/(powp*p);
     ll cnt=hi-lo;
     total += (i128)2*cnt*((i128)k*cnt_before - sum_before);
     cnt_before+=cnt; sum_before+=(i128)k*cnt;
     if(powp>N/p) break;
     powp*=p; k++;
   }
 }
 // large primes grouped by q=floor(N/p), q=1..lim-1 (p>lim)
 for(ll q=1;q<lim;q++){
   ll hi=N/q; ll lo=N/(q+1);
   ll pi_hi=S[hi<=lim?id1[hi]:id2[N/hi]];
   ll pi_lo=S[lo<=lim?id1[lo]:id2[N/lo]];
   ll cnt=pi_hi-pi_lo;
   if(cnt) total += (i128)cnt*2*q*(N-q);
 }
 // print total exact
 char buf[64];int i=0; if(total==0)puts("0"); else {while(total>0){buf[i++]='0'+total%10;total/=10;} while(i--)putchar(buf[i]); putchar('\n');}
 return 0;
}
"""


def _run(args):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O3", "-o", exe, src, "-lm"],
                       check=True)
        env = dict(os.environ)

        out = subprocess.run([exe] + [str(a) for a in args],
                             capture_output=True, text=True, check=True, env=env)
    return out.stdout.strip()


def solve():
    assert int(_run([10])) == 210
    assert int(_run([100])) == 37018
    return int(_run([10**12])) % 1_000_000_007


if __name__ == "__main__":
    print(solve())

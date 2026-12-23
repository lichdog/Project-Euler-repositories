"""Sextuplet norms: a summatory multiplicative function at 10^12.

https://projecteuler.net/problem=715

For a prime p dividing k, the condition gcd(sum x_i^2, k^2) = 1 only
requires sum x_i^2 not 0 modulo p.  Counting 6-tuples over F_p with
nonzero sum of squares (using the quadratic character chi modulo 4)
shows the k-th term of G simplifies to
    T(k) = k^3 prod_{odd p|k} (1 - chi(p)/p^3),
a multiplicative function with T(p) = p^3 - chi(p) and
T(p^e) = p^(3e) - chi(p) p^(3e-3) for odd p, T(2^e) = 8^e.
Its summatory function at 10^12 is evaluated by a Min_25 sieve: the
prime sums of p^3 and of chi(p) over distinct floor(N/i) values are
sieved separately (both extensions are completely multiplicative),
then the standard Min_25 recursion over prime powers finishes the
sum, all modulo 1,000,000,007 in a C helper.

Answer: 883188017
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll;
const ll MOD=1000000007LL;
ll N; int lim; ll *vals; int mvals; int *id1,*id2;
ll *Aarr; ll *Barr; // B as int64 exact-ish
int *primes; int np; ll *Apref; ll *Bpref;
static inline int getIdx(ll n){ return n<=lim?id1[n]:id2[N/n]; }
ll solve_rec(ll n,int s){
 if(n<=1) return 0;
 if(s<np && primes[s]>n) return 0;
 int idx=getIdx(n);
 ll prime_sum = (Aarr[idx]-Barr[idx])%MOD;
 ll sub = (Apref[s]-Bpref[s])%MOD;
 ll res = (prime_sum-sub)%MOD;
 for(int i=s;i<np;i++){
   ll p=primes[i]; if(p*p>n) break;
   ll chi = (p==2)?0:((p%4==1)?1:-1);
   ll p3mod = (__int128)(p%MOD)*(p%MOD)%MOD*(p%MOD)%MOD;
   ll pow3e=p3mod; // p^{3e}
   ll pow3e_3=1; // p^{3e-3}
   ll pe=p;
   for(int e=1; pe<=n; e++){
     ll Tpe;
     if(p==2){ Tpe=pow3e; } else { Tpe=(pow3e - chi*pow3e_3)%MOD; }
     ll subres=solve_rec(n/pe,i+1);
     if(e>1) subres+=1;
     res=(res+Tpe%MOD*(subres%MOD))%MOD;
     if(pe>n/p) break;
     pe*=p; pow3e_3=pow3e; pow3e=pow3e*p3mod%MOD;
   }
 }
 return res;
}
int main(int argc,char**argv){
 N=atoll(argv[1]);
 lim=sqrtl((long double)N); while((ll)(lim+1)*(lim+1)<=N)lim++; while((ll)lim*lim>N)lim--;
 vals=malloc((2*lim+5)*sizeof(ll)); mvals=0;
 for(int i=1;i<=lim;i++) vals[mvals++]=i;
 for(int i=lim;i>=1;i--){ll v=N/i; if(v>lim) vals[mvals++]=v;}
 id1=malloc((lim+1)*sizeof(int)); id2=malloc((lim+1)*sizeof(int));
 for(int i=0;i<mvals;i++){ll v=vals[i]; if(v<=lim)id1[v]=i; else id2[N/v]=i;}
 Aarr=malloc(mvals*sizeof(ll)); Barr=malloc(mvals*sizeof(ll));
 for(int i=0;i<mvals;i++){ll v=vals[i];
   __int128 t=(__int128)v*(v+1)/2; ll sum3=(ll)((t%MOD)*(t%MOD)%MOD);
   Aarr[i]=(sum3-1+MOD)%MOD; // sum i=2..v i^3
   ll chi_sum; int r=v%4; chi_sum=(r==1||r==2)?1:0; // sum_{i=1}^v chi(i)
   Barr[i]=chi_sum-1; // exclude i=1 chi=1
 }
 // primes up to lim
 unsigned char *comp=calloc(lim+1,1); primes=malloc((lim/10+1000)*sizeof(int)); np=0;
 for(int i=2;i<=lim;i++){if(!comp[i])primes[np++]=i; if((ll)i*i<=lim) for(ll j=1LL*i*i;j<=lim;j+=i)comp[j]=1;}
 Apref=malloc((np+1)*sizeof(ll)); Bpref=malloc((np+1)*sizeof(ll)); Apref[0]=0;Bpref[0]=0;
 for(int i=0;i<np;i++){ll p=primes[i]; ll p3=(__int128)(p%MOD)*(p%MOD)%MOD*(p%MOD)%MOD; Apref[i+1]=(Apref[i]+p3)%MOD; ll chi=(p==2)?0:((p%4==1)?1:-1); Bpref[i+1]=Bpref[i]+chi;}
 // Min25 first stage
 for(int pi=0;pi<np;pi++){
   ll p=primes[pi]; ll p2=p*p; if(p2>N)break;
   ll p3mod=(__int128)(p%MOD)*(p%MOD)%MOD*(p%MOD)%MOD;
   ll chi=(p==2)?0:((p%4==1)?1:-1);
   for(int i=mvals-1;i>=0;i--){
     ll v=vals[i]; if(v<p2)break;
     int idx=getIdx(v/p);
     Aarr[i]=(Aarr[i]-p3mod*((Aarr[idx]-Apref[pi])%MOD))%MOD;
     if(chi) Barr[i]-=chi*(Barr[idx]-Bpref[pi]);
   }
 }
 ll ans=(1+solve_rec(N,0))%MOD; if(ans<0)ans+=MOD;
 printf("%lld\n",ans);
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
    assert int(_run([10])) == 3053
    assert int(_run([10**5])) == 157612967
    return int(_run([10**12]))


if __name__ == "__main__":
    print(solve())

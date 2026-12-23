"""Project Euler 864: Square + 1 = Squarefree.
https://projecteuler.net/problem=864

Summary: count x<=123567101113 with x^2+1 squarefree.
Approach: inclusion-exclusion gives sum_d mu(d) #{x: d^2 | x^2+1}.  Only
squarefree d with all prime factors 1 mod 4 contribute.  For d<=10^8 a DFS
enumerates such d, maintaining the roots of x^2=-1 modulo d^2 by CRT from
Hensel-lifted prime roots.  For d>10^8 write x^2+1=m d^2 with
m<1.53*10^6; then x^2-m d^2=-1 is a negative Pell equation, solved for all
m by continued fractions, and mu(d) is added for each solution with d>10^8.
A C helper does both parts; it reproduces C(10)=9 and C(1000)=895, and the
same total was obtained with the split at 2*10^8 during development.
Answer: 110572936177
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
typedef unsigned long long ull;
typedef __int128 i128;
ll N,D;
int *primes;int nprimes;
ull *root_cache;
ll total=0;
ll modpow_ll(ll a,ll e,ll mod){
 ll r=1%mod;a%=mod;
 while(e){if(e&1)r=(i128)r*a%mod;a=(i128)a*a%mod;e>>=1;}
 return r;
}
ll egcd_inv(ll a,ll mod){
 ll b=mod,x0=0,x1=1;
 while(a>1){ll q=a/b,t=b;b=a%b;a=t;t=x0;x0=x1-q*x0;x1=t;}
 if(x1<0)x1+=mod;
 return x1;
}
ull prime_root(int idx){
 if(root_cache[idx])return root_cache[idx];
 ll p=primes[idx],s0=0;
 for(ll a=2;;a++){
   ll cand=modpow_ll(a,(p-1)/4,p);
   if((i128)cand*cand%p==p-1){s0=cand;break;}
 }
 ll numerator=(ll)(((i128)s0*s0+1)/p);
 ll inv=egcd_inv((2*s0)%p,p);
 ll t=(p-(i128)(numerator%p)*inv%p)%p;
 ull s=(ull)s0+(ull)p*(ull)t;
 root_cache[idx]=s;
 return s;
}
ull roots_buf[16][64];
void dfs(int start,ll d,int mu,int nroots,int depth){
 ull mod=(ull)d*(ull)d;
 ll cnt=0;
 for(int i=0;i<nroots;i++){
   ull a=roots_buf[depth][i];
   if(a>=1&&a<=(ull)N)cnt+=(N-(ll)a)/(ll)mod+1;
   else if(a==0)cnt+=N/(ll)mod;
 }
 total+=mu*cnt;
 if(depth>=6)return;
 for(int i=start;i<nprimes;i++){
   ll p=primes[i];
   if(p>D/d)break;
   ull P=(ull)p*(ull)p;
   ull s=prime_root(i),s2=P-s;
   ll invM=egcd_inv((ll)(mod%P),(ll)P);
   int nr2=0;
   for(int j=0;j<nroots;j++){
     ull r=roots_buf[depth][j];
     ull ss[2]={s,s2};
     for(int k=0;k<2;k++){
       ll diff=(ll)ss[k]-(ll)(r%P);
       diff%=(ll)P;if(diff<0)diff+=(ll)P;
       ull t=(ull)((i128)diff*invM%(ll)P);
       roots_buf[depth+1][nr2++]=r+mod*t;
     }
   }
   dfs(i+1,d*p,-mu,nr2,depth+1);
 }
}
int *small_primes;int nsmall;
int mobius_ll(ll n){
 if(n==1)return 1;
 int cnt=0;
 for(int i=0;i<nsmall&&(ll)small_primes[i]*small_primes[i]<=n;i++){
   ll p=small_primes[i];
   if(n%p==0){cnt++;n/=p;if(n%p==0)return 0;}
 }
 if(n>1)cnt++;
 return (cnt%2)?-1:1;
}
ll tail_pell(void){
 ll Mmax=(ll)(((i128)N*N+1)/((i128)D*D));
 int S=1000000;
 char *comp=calloc(S+1,1);
 small_primes=malloc(80000*sizeof(int));nsmall=0;
 for(int i=2;i<=S;i++)if(!comp[i]){
   small_primes[nsmall++]=i;
   if((ll)i*i<=S)for(ll j=1LL*i;j<=S;j+=i)comp[j]=1;
 }
 ll tail=0;
 static int period[10000];
 for(ll m=2;m<=Mmax;m++){
   ll a0=sqrt((double)m);
   while((a0+1)*(a0+1)<=m)a0++;
   while(a0*a0>m)a0--;
   if(a0*a0==m)continue;
   int plen=0;ll num=0,den=1,a=a0;
   while(1){
     num=den*a-num;
     den=(m-num*num)/den;
     a=(a0+num)/den;
     period[plen++]=(int)a;
     if(a==2*a0)break;
   }
   if(plen%2==0)continue;
   i128 p_m2=0,p_m1=1,q_m2=1,q_m1=0;
   int too_big=0;
   for(int i=-1;i<plen-1;i++){
     ll ai=(i==-1?a0:period[i]);
     i128 p=ai*p_m1+p_m2;
     i128 q=ai*q_m1+q_m2;
     p_m2=p_m1;p_m1=p;q_m2=q_m1;q_m1=q;
     if(p_m1>N){too_big=1;break;}
   }
   if(too_big||p_m1>N)continue;
   ll x=(ll)p_m1,d=(ll)q_m1;
   i128 u=(i128)x*x+(i128)m*d*d;
   i128 v=(i128)2*x*d;
   while(x<=N){
     if(d>D)tail+=mobius_ll(d);
     i128 nx=(i128)x*u+(i128)m*d*v;
     i128 nd=(i128)x*v+(i128)d*u;
     if(nx>N)break;
     x=(ll)nx;d=(ll)nd;
   }
 }
 return tail;
}
int main(int argc,char**argv){
 N=atoll(argv[1]);D=atoll(argv[2]);
 char *comp=calloc(D+1,1);
 primes=malloc((D/10+100)*sizeof(int));nprimes=0;
 for(ll i=2;i<=D;i++)if(!comp[i]){
   if(i%4==1)primes[nprimes++]=(int)i;
   if(i*i<=D)for(ll j=i*i;j<=D;j+=i)comp[j]=1;
 }
 root_cache=calloc(nprimes,sizeof(ull));
 roots_buf[0][0]=0;
 dfs(0,1,1,1,0);
 total+=tail_pell();
 printf("%lld\n",total);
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
    assert run_c(["10", "5"]) == "9"
    assert run_c(["1000", "50"]) == "895"
    ans = int(run_c(["123567101113", "100000000"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

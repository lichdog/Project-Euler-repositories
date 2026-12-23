"""Sum of 2^(number of prime factors with multiplicity) up to 10^14.

https://projecteuler.net/problem=708

Let f(n) = 2^Omega(n).  Its Dirichlet convolution factorisation
f = d * g, where d is the divisor-count function, has g supported on
squarefull numbers: g(p^e) = 2^(e-2) for e >= 2 and g(p) = 0.
Hence S(N) = sum_m g(m) D(N/m), where D is the divisor summatory
function.  Squarefull m are enumerated uniquely as a^2 b^3 with b
squarefree; g(a^2 b^3) is expressed through Omega and omega of a and
b and their common prime factors.  D(y) for y <= 10^7 is precomputed
by sieve, and for larger y (only small m) by the hyperbola formula.
A C helper carries out the enumeration.

Answer: 28874142998632109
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
ll isqrt_ll(ll x){ll r=sqrtl((long double)x);while((i128)(r+1)*(r+1)<=x)r++;while((i128)r*r>x)r--;return r;}
ll Dhyper(ll y){ll s=isqrt_ll(y);i128 sum=0;for(ll i=1;i<=s;i++)sum+=y/i;return (ll)(2*sum-(i128)s*s);}
void print128(i128 x){char buf[64];int i=0;if(x==0){puts("0");return;}while(x>0){buf[i++]='0'+x%10;x/=10;}while(i--)putchar(buf[i]);putchar('\n');}
int main(int argc,char**argv){
 ll N=atoll(argv[1]);
 int Y0=10000000; if(N<Y0)Y0=(int)N;
 unsigned short *dcnt=calloc(Y0+1,sizeof(unsigned short));
 for(int i=1;i<=Y0;i++) for(int j=i;j<=Y0;j+=i) dcnt[j]++;
 ll *Dpre=malloc((Y0+1)*sizeof(ll)); Dpre[0]=0; for(int i=1;i<=Y0;i++)Dpre[i]=Dpre[i-1]+dcnt[i]; free(dcnt);
 int Amax=(int)isqrt_ll(N);
 // sieve primes up to Amax, omega/Omega for a
 unsigned char *comp=calloc(Amax+1,1);
 int *primes=malloc((Amax/10+1000)*sizeof(int)); int np=0;
 for(int i=2;i<=Amax;i++){if(!comp[i])primes[np++]=i; if((ll)i*i<=Amax) for(ll j=1LL*i*i;j<=Amax;j+=i)comp[j]=1;}
 // Actually above sieve marking may be incomplete? standard: for i prime mark multiples starting i*i; comp for larger primes set by smaller. ok
 unsigned char *omega=calloc(Amax+1,1); unsigned char *Omega=calloc(Amax+1,1);
 for(int pi=0;pi<np;pi++){int p=primes[pi];
   for(int j=p;j<=Amax;j+=p)omega[j]++;
   for(ll pw=p;pw<=Amax;pw*=p){for(ll j=pw;j<=Amax;j+=pw)Omega[j]++; if(pw>Amax/p)break;}
 }
 ll *Aval=malloc((Amax+1)*sizeof(ll)); Aval[0]=0; if(Amax>=1)Aval[1]=1;
 for(int a=2;a<=Amax;a++){int e=2*Omega[a]-2*omega[a]; Aval[a]=1LL<<e;}
 // squarefree b up to N^(1/3)
 int Bmax=pow((double)N,1.0/3.0)+2; while((i128)(Bmax+1)*(Bmax+1)*(Bmax+1)<=N)Bmax++; while((i128)Bmax*Bmax*Bmax>N)Bmax--;
 unsigned char *sqfree=malloc(Bmax+1); memset(sqfree,1,Bmax+1); sqfree[0]=0;
 for(int p=2;(ll)p*p<=Bmax;p++) if(!comp[p]){int p2=p*p; for(int j=p2;j<=Bmax;j+=p2)sqfree[j]=0;}
 // b list with prime factors (factor by trial primes)
 typedef struct{int b; ll b3; int omega; int pf[6]; int npf;} Binfo;
 Binfo *blist=malloc((Bmax+1)*sizeof(Binfo)); int nb=0;
 for(int b=1;b<=Bmax;b++) if(sqfree[b]){
   Binfo *bi=&blist[nb++]; bi->b=b; bi->b3=(ll)b*b*b; bi->omega=omega[b]; bi->npf=0;
   int x=b; for(int pi=0;pi<np && primes[pi]*primes[pi]<=x;pi++){int p=primes[pi]; if(x%p==0){bi->pf[bi->npf++]=p; while(x%p==0)x/=p;}}
   if(x>1)bi->pf[bi->npf++]=x;
 }
 int *mark=calloc(Bmax+1,sizeof(int)); int curmark=1;
 i128 total=0;
 // factor a to mark prime factors <=Bmax: use trial division by primes up to sqrt(a) each a would be heavy.
 // Instead precompute spf up to Amax using primes: spf array int
 int *spf=malloc((Amax+1)*sizeof(int)); for(int i=0;i<=Amax;i++)spf[i]=i;
 for(int pi=0;pi<np;pi++){int p=primes[pi]; if((ll)p*p>Amax)break; for(ll j=1LL*p;j<=Amax;j+=p) if(spf[j]==j)spf[j]=p;}
 for(int a=1;a<=Amax;a++){
   ll a2=(ll)a*a; ll maxb3=N/a2;
   // binary search nb limit
   int lo=0,hi=nb; while(lo<hi){int mid=(lo+hi)/2; if(blist[mid].b3<=maxb3)lo=mid+1;else hi=mid;}
   int lim=lo; if(lim==0)continue;
   curmark++;
   int x=a; while(x>1){int p=spf[x]; if(p<=Bmax)mark[p]=curmark; while(x%p==0)x/=p;}
   ll A=Aval[a];
   for(int i=0;i<lim;i++){
     Binfo *bi=&blist[i]; int inter=0; for(int j=0;j<bi->npf;j++) if(mark[bi->pf[j]]==curmark)inter++;
     ll g=A * (1LL<<bi->omega) * (1LL<<(2*inter));
     ll m=a2*bi->b3; ll y=N/m;
     ll D = (y<=Y0)?Dpre[y]:Dhyper(y);
     total += (i128)g*D;
   }
 }
 print128(total);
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
    assert int(_run([100])) == 811
    assert int(_run([10**8])) == 9613563919
    return int(_run([10**14]))


if __name__ == "__main__":
    print(solve())

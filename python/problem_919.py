"""Problem 919: Sum of perimeters of fortunate triangles up to perimeter 10^7.
Approach: The orthocentre condition is equivalent to some angle having
|cos| = 1/4, i.e. 2z^2 = 2x^2 +/- xy + 2y^2 for the sides x, y around that
angle and opposite side z.  Completing the square gives
(4z)^2 - (4x +/- y)^2 = 15y^2; writing the two factors as
u = g*d1*alpha^2 and v = g*d2*beta^2 with d1*d2 = 15, gcd(alpha,beta) = 1 and
y = g*alpha*beta parametrises all solutions.  For a primitive triangle g must
be a power of two at most 64, so enumerating these parameters (in an embedded
C helper), deduplicating primitive triples, and adding all multiples gives
the sum.
Answer: 134222859969633
Link: https://projecteuler.net/problem=919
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
static ll Pglob;
static __int128 *table;
static size_t tsize,tcount;
static unsigned long long hash128(__int128 x){ unsigned long long h=(unsigned long long)x*11995408973635179863ULL; h^=(unsigned long long)(x>>64)*1099511628211ULL; return h; }
static void insert_triple(ll a,ll b,ll c){
    ll t; if(a>b){t=a;a=b;b=t;} if(b>c){t=b;b=c;c=t;} if(a>b){t=a;a=b;b=t;}
    __int128 key=((__int128)a<<48)|((__int128)b<<24)|(unsigned int)c;
    size_t mask=tsize-1; size_t i=hash128(key)&mask;
    while(table[i]!=0){ if(table[i]==key) return; i=(i+1)&mask; }
    table[i]=key; tcount++;
}
static int igcd(int a,int b){ while(b){int t=a%b;a=b;b=t;} return a; }
int main(int argc,char**argv){
    Pglob=atoll(argv[1]);
    tsize=1024; while(tsize < (size_t)(Pglob/2+1024)) tsize*=2;
    table=calloc(tsize,sizeof(__int128));
    int ds[4][2]={{1,15},{3,5},{5,3},{15,1}};
    for(int di=0;di<4;di++){
      int d1=ds[di][0],d2=ds[di][1];
      for(ll g=1;g<=64;g*=2){
        ll amax=sqrt((long double)(8*Pglob)/(g*d1));
        for(ll alpha=1;alpha<=amax;alpha++){
          ll u=g*d1*alpha*alpha;
          // perimeter bound for s=+1 (weaker): 3v-u+6y<=8P, v=g*d2*beta^2,y=g*alpha*beta
          // solve 3*g*d2*beta^2+6*g*alpha*beta-(8P+u)<=0
          long double A=(long double)g*d2, B=3.0L*g*alpha, C=-4.0L*Pglob;
          ll bmax=(ll)((-B+sqrtl(B*B-4*A*C))/(2*A));
          if(bmax<1) continue;
          for(ll beta=1;beta<=bmax;beta++){
            ll v=g*d2*beta*beta;
            if(((u+v)&7)!=0) continue;
            if(igcd((int)alpha,(int)beta)!=1) continue;
            ll y=g*alpha*beta;
            ll z=(u+v)/8;
            for(int si=0;si<2;si++){
              int s=si?1:-1;
              ll numerator=(v-u)/2 - s*y;
              if(numerator<=0 || numerator%4!=0) continue;
              ll x=numerator/4;
              if(x+y+z>Pglob) continue;
              if(igcd((int)igcd((int)x,(int)y),(int)z)!=1) continue;
              insert_triple(x,y,z);
            }
          }
        }
      }
    }
    __int128 total=0;
    for(size_t i=0;i<tsize;i++) if(table[i]){
        ll a=(ll)(table[i]>>48); ll b=(ll)((table[i]>>24)&0xffffff); ll c=(ll)(table[i]&0xffffff);
        ll p0=a+b+c; ll T=Pglob/p0;
        total += (__int128)p0*T*(T+1)/2;
    }
    char buf[64];int pos=0;char rev[64];int rp=0;__int128 tt=total;
    if(tt==0)rev[rp++]='0';
    while(tt){rev[rp++]='0'+(int)(tt%10);tt/=10;}
    while(rp)buf[pos++]=rev[--rp];buf[pos]=0;
    printf("%s\n",buf);
    return 0;
}

"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "fortunate.c")
        exe = os.path.join(tmp, "fortunate")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run(
            [exe, "10000000"], check=True, capture_output=True, text=True
        )
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

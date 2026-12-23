"""
Project Euler 769: Binary Quadratic Form
https://projecteuler.net/problem=769

Count primitive representations of a square z^2 <= (10^14)^2 by
x^2 + 5xy + 3y^2 with x, y > 0, counting multiple representations
separately.

Approach: completing the square, with
alpha = ((2x + 5y) + y sqrt(13)) / 2, the equation says
Norm(alpha) = z^2 in Q(sqrt(13)).  Primitivity forces alpha to be a
square, alpha = gamma^2 with gamma = (a + b sqrt(13)) / 2,
a congruent to b modulo 2 and a, b > 0.  Then
    y = ab,  x = (a^2 - 10ab + 13b^2) / 4,  z = |a^2 - 13b^2| / 4,
and x > 0 forces a/b < 5 - 2 sqrt(3) or a/b > 5 + 2 sqrt(3).
Primitivity leaves two families: a, b odd and coprime with 13 not
dividing a and |a^2 - 13b^2| <= 4N; or a = 2p, b = 2q with p, q of
opposite parity, coprime, 13 not dividing p and
|p^2 - 13q^2| <= N.  Coprimality is imposed by Mobius inversion
over odd d not divisible by 13.  For each d the lattice points in
the two sectors are counted by iterating over q and counting the
admissible p in an interval with the required parity and
p not divisible by 13, in an embedded C helper.  This gives
C(1000) = 142 and C(10^6) = 142463.

Answer: 14246712611506
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef long long ll;
typedef unsigned __int128 u128;
static int pref[2][26];
static ll isqrt128(u128 n){
    ll r=(ll)sqrt((double)n);
    while((u128)(r+1)*(r+1)<=n)r++;
    while((u128)r*r>n)r--;
    return r;
}
static ll ceil_sqrt128(u128 n){ ll r=isqrt128(n); return (u128)r*r==n?r:r+1; }
static inline ll count_upto(ll X,int parity){
    if(X<=0)return 0;
    return (X/26)*12+pref[parity][X%26];
}
static inline ll count_interval(ll L,ll R,int parity){
    if(R<L)return 0;
    return count_upto(R,parity)-count_upto(L-1,parity);
}
static ll count_points(ll B,int mode){
    ll total=0;
    const double c1=5.0-2.0*sqrt(3.0);
    const double c2=5.0+2.0*sqrt(3.0);
    ll qmax=(ll)sqrt((double)B/10.64101615137755)+1;
    for(ll q=1;q<=qmax;q++){
        if(mode==1 && (q&1)==0)continue;
        u128 q2=(u128)q*q;
        ll p_hi=(ll)ceil(c1*(double)q)-1;
        while(p_hi>=1){ ll d=5*q-p_hi; if(d>0&&(u128)d*d>12*q2)break; p_hi--; }
        while(1){ ll p=p_hi+1; ll d=5*q-p; if(d>0&&(u128)d*d>12*q2)p_hi=p; else break; }
        if(p_hi<1)continue;
        ll p_lo=1;
        if(13*q2>(u128)B)p_lo=ceil_sqrt128(13*q2-B);
        int parity=(mode==1)?1:(1-(int)(q&1));
        total+=count_interval(p_lo,p_hi,parity);
    }
    qmax=(ll)sqrt((double)B/58.64101615137755)+1;
    for(ll q=1;q<=qmax;q++){
        if(mode==1 && (q&1)==0)continue;
        u128 q2=(u128)q*q;
        ll p_lo=(ll)floor(c2*(double)q)+1;
        while(p_lo>1){ ll p=p_lo-1; ll d=p-5*q; if(d>0&&(u128)d*d>12*q2)p_lo=p; else break; }
        while(1){ ll d=p_lo-5*q; if(d>0&&(u128)d*d>12*q2)break; p_lo++; }
        ll p_hi=isqrt128(13*q2+B);
        int parity=(mode==1)?1:(1-(int)(q&1));
        total+=count_interval(p_lo,p_hi,parity);
    }
    return total;
}
int main(int argc,char**argv){
    for(int parity=0;parity<2;parity++){
        int c=0;
        for(int r=0;r<26;r++){ if((r&1)==parity && r%13!=0)c++; pref[parity][r]=c; }
    }
    ll N=atoll(argv[1]);
    int D=6000000;
    signed char *mu=malloc(D+1);
    unsigned char *comp=calloc(D+1,1);
    int *primes=malloc(sizeof(int)*500000);int np=0;
    mu[1]=1;
    for(int i=2;i<=D;i++){
        if(!comp[i]){primes[np++]=i;mu[i]=-1;}
        for(int j=0;j<np;j++){ long long v=1LL*i*primes[j]; if(v>D)break; comp[v]=1;
            if(i%primes[j]==0){mu[v]=0;break;} else mu[v]=-mu[i]; }
    }
    __int128 total=0;
    for(ll d=1;d*d<=N;d+=2){
        if(d%13==0||mu[d]==0)continue;
        ll B=N/(d*d);
        if(B<12)break;
        total+=mu[d]*count_points(B,0);
    }
    for(ll d=1;d*d<=4*N;d+=2){
        if(d%13==0||mu[d]==0)continue;
        ll B=4*N/(d*d);
        if(B<12)break;
        total+=mu[d]*count_points(B,1);
    }
    char buf[64];int pos=0;
    if(total==0)buf[pos++]='0';
    while(total>0){buf[pos++]='0'+(int)(total%10);total/=10;}
    for(int i=pos-1;i>=0;i--)putchar(buf[i]);
    putchar('\n');
    return 0;
}

"""


def compute(limit: int) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(
            ["cc", "-O2", "-o", str(binary), str(source), "-lm"], check=True
        )
        output = subprocess.run(
            [str(binary), str(limit)], check=True, capture_output=True, text=True
        ).stdout.strip()
    return int(output)


def solve() -> int:
    answer = compute(10**14)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

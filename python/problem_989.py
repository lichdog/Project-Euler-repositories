"""Problem 989: Sum_{n<=10^14} F_n G(n) modulo 10^9+9, where G(n) counts roots of x^2=x+1 modulo n.
Approach: G(n) equals the number of primitive representations n=a^2-ab-b^2
with a>=2b>0 (norm form of Z[phi]; verified against brute-force root counts
for n<=500 in the code). Writing F_n=(phi^n-psi^n)/sqrt(5) in the field
mod 10^9+9 turns the sum into primitive-pair exponential sums
P_w=sum w^{a^2-ab-b^2} for w=phi,psi. Mobius inversion over gcd(a,b)=g
gives P_w=sum_g mu(g) A_{w^{g^2}}(10^14/g^2), where A_W(M) sums W^{Q(a,b)}
over all a>=2b>0 with Q<=M. Substituting m=2a-b, t=b (so 4Q=m^2-5t^2) and
splitting on the parity of t expresses A_W(M) through sliding-window sums
of w^{k^2} and w^{j(j+1)} type terms, which are precomputed once for both
w=phi and w=psi; each g then costs O(sqrt(10^14)/g) table lookups in
embedded C. The published checkpoint at 10^3 is asserted.
Answer: 697845151
Link: https://projecteuler.net/problem=989
"""
import subprocess
import tempfile
from math import gcd
from pathlib import Path

MOD = 10 ** 9 + 9

C_SOURCE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef long long ll;
static const uint32_t MOD=1000000009u;
static uint64_t BARRETT_MU;
static inline uint32_t mulmod(uint32_t a,uint32_t b){
    uint64_t x=(uint64_t)a*b;
    uint64_t q=(uint64_t)(((unsigned __int128)x*BARRETT_MU)>>64);
    int64_t r=(int64_t)x-(int64_t)(q*MOD);
    while(r>=(int64_t)MOD) r-=MOD;
    while(r<0) r+=MOD;
    return (uint32_t)r;
}
static uint32_t powmod(uint32_t a,ll e){uint32_t r=1;while(e){if(e&1)r=mulmod(r,a);a=mulmod(a,a);e>>=1;}return r;}
static ll isqrt_ll(ll x){ll r=(ll)sqrt((double)x);while((__int128)(r+1)*(r+1)<=x)++r;while((__int128)r*r>x)--r;return r;}
static void gen_sq_pair(uint32_t b1,uint32_t b2,ll n,uint64_t*arr){
    uint32_t c1=1,c2=1,r1=b1,r2=b2,s1=mulmod(b1,b1),s2=mulmod(b2,b2);
    for(ll k=0;k<n;k++){arr[k]=((uint64_t)c2<<32)|c1;c1=mulmod(c1,r1);r1=mulmod(r1,s1);c2=mulmod(c2,r2);r2=mulmod(r2,s2);}
}
static void gen_pronic_pair(uint32_t b1,uint32_t b2,ll n,uint64_t*arr){
    uint32_t c1=1,c2=1,r1=mulmod(b1,b1),r2=mulmod(b2,b2),s1=r1,s2=r2;
    for(ll j=0;j<n;j++){arr[j]=((uint64_t)c2<<32)|c1;c1=mulmod(c1,r1);r1=mulmod(r1,s1);c2=mulmod(c2,r2);r2=mulmod(r2,s2);}
}
static int32_t mod_norm128(__int128 x){int64_t r=(int64_t)(x%MOD);if(r<0)r+=MOD;return (int32_t)r;}

int main(int argc,char**argv){
    BARRETT_MU=(uint64_t)(((unsigned __int128)1<<64)/MOD);
    ll L=atoll(argv[1]);
    uint32_t phi=(uint32_t)atoll(argv[2]),psi=(uint32_t)atoll(argv[3]),sqrt5=(uint32_t)atoll(argv[4]);
    ll S=isqrt_ll(L);
    ll nT=3*S/2+5,nOdd=3*S/2+5,nT5=S/2+5,nOdd5=S/2+5;
    uint64_t *T=malloc(nT*8),*O=malloc(nOdd*8),*T5=malloc(nT5*8),*O5=malloc(nOdd5*8);
    if(!T||!O||!T5||!O5){fprintf(stderr,"alloc fail\n");return 1;}
    gen_sq_pair(phi,psi,nT,T);
    gen_pronic_pair(phi,psi,nOdd,O);
    gen_sq_pair(powmod(phi,MOD-6),powmod(psi,MOD-6),nT5,T5);
    gen_pronic_pair(powmod(phi,MOD-6),powmod(psi,MOD-6),nOdd5,O5);
    int8_t *mu=malloc(S+1); uint8_t *comp=calloc(S+1,1);
    int *primes=malloc((S+100)*sizeof(int)); ll pcnt=0; mu[1]=1;
    for(ll i=2;i<=S;i++){
        if(!comp[i]){primes[pcnt++]=(int)i;mu[i]=-1;}
        for(ll j=0;j<pcnt;j++){ll p=primes[j];if(i*p>S)break;comp[i*p]=1;if(i%p==0){mu[i*p]=0;break;}mu[i*p]=-mu[i];}
    }
    __int128 Pphi=0,Ppsi=0;
    uint32_t inv_phi=MOD-psi,inv_psi=MOD-phi;
    for(ll g=1;g<=S;g++){
        int mug=mu[g]; if(!mug)continue;
        ll M=L/(g*g),sqrtM=isqrt_ll(M);
        // even
        __int128 acc_phi=0,acc_psi=0;
        ll win_lo=3,win_hi=2; // empty window [win_lo,win_hi]
        int32_t wphi=0,wpsi=0;
        ll m_hi=isqrt_ll(M+5);
        for(ll tp=1;2*tp<=sqrtM;tp++){
            ll m_lo=3*tp;
            ll lim=M+5*tp*tp;
            while((m_hi+1)*(m_hi+1)<=lim)m_hi++;
            while(win_hi<m_hi){++win_hi;uint64_t v=T[g*win_hi];wphi+=(uint32_t)v;if(wphi>=MOD)wphi-=MOD;wpsi+=(uint32_t)(v>>32);if(wpsi>=MOD)wpsi-=MOD;}
            while(win_lo<m_lo){uint64_t v=T[g*win_lo];wphi-=(uint32_t)v;if(wphi<0)wphi+=MOD;wpsi-=(uint32_t)(v>>32);if(wpsi<0)wpsi+=MOD;++win_lo;}
            uint64_t f=T5[g*tp];
            acc_phi+=(__int128)wphi*(uint32_t)f;
            acc_psi+=(__int128)wpsi*(uint32_t)(f>>32);
        }
        // odd
        __int128 oacc_phi=0,oacc_psi=0;
        win_lo=1;win_hi=0;wphi=0;wpsi=0;
        ll r=isqrt_ll(4*M+5);
        int g_odd=g&1;
        for(ll t=1;t<=sqrtM;t+=2){
            ll m_lo=(3*t-1)/2;
            ll lim=4*M+5*t*t;
            while((r+1)*(r+1)<=lim)r++;
            ll m_hi=(r-1)/2;
            while(win_hi<m_hi){++win_hi;uint64_t v=g_odd?O[(g*(2*win_hi+1)-1)/2]:T[g*win_hi+g/2];
                wphi+=(uint32_t)v;if(wphi>=MOD)wphi-=MOD;wpsi+=(uint32_t)(v>>32);if(wpsi>=MOD)wpsi-=MOD;}
            while(win_lo<m_lo){uint64_t v=g_odd?O[(g*(2*win_lo+1)-1)/2]:T[g*win_lo+g/2];
                wphi-=(uint32_t)v;if(wphi<0)wphi+=MOD;wpsi-=(uint32_t)(v>>32);if(wpsi<0)wpsi+=MOD;++win_lo;}
            uint64_t f=g_odd?O5[(g*t-1)/2]:T5[g*t/2];
            oacc_phi+=(__int128)wphi*(uint32_t)f;
            oacc_psi+=(__int128)wpsi*(uint32_t)(f>>32);
        }
        int64_t Aphi=mod_norm128(acc_phi),Apsi=mod_norm128(acc_psi);
        if(g_odd){Aphi+=mulmod(inv_phi,(uint32_t)mod_norm128(oacc_phi));Apsi+=mulmod(inv_psi,(uint32_t)mod_norm128(oacc_psi));}
        else{Aphi+=mod_norm128(oacc_phi);Apsi+=mod_norm128(oacc_psi);}
        if(Aphi>=MOD)Aphi-=MOD;
        if(Apsi>=MOD)Apsi-=MOD;
        Pphi+=mug*Aphi;Ppsi+=mug*Apsi;
    }
    int64_t diff=mod_norm128(Pphi)-mod_norm128(Ppsi);if(diff<0)diff+=MOD;
    printf("%u\n",mulmod((uint32_t)diff,powmod(sqrt5,MOD-2)));
    return 0;
}
'''


def _tonelli(n, p):
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t != 1:
        i, tt = 1, t * t % p
        while tt != 1:
            tt = tt * tt % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


def _check_representation(limit=500):
    counts = [0] * (limit + 1)
    b = 1
    while b * b <= limit:
        a = 2 * b
        while a * a - a * b - b * b <= limit:
            if gcd(a, b) == 1:
                counts[a * a - a * b - b * b] += 1
            a += 1
        b += 1
    for n in range(1, limit + 1):
        roots = sum(1 for x in range(n) if (x * x - x - 1) % n == 0)
        assert counts[n] == roots, n


def solve():
    _check_representation()
    sqrt5 = _tonelli(5, MOD)
    assert sqrt5 * sqrt5 % MOD == 5
    inv2 = (MOD + 1) // 2
    phi = (1 + sqrt5) * inv2 % MOD
    psi = (1 - sqrt5) * inv2 % MOD
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "p989.c"
        exe = Path(tmp) / "p989"
        src.write_text(C_SOURCE)
        subprocess.run(["gcc", "-O3", str(src), "-o", str(exe), "-lm"],
                       check=True, capture_output=True, text=True)

        def run(limit):
            out = subprocess.run(
                [str(exe), str(limit), str(phi), str(psi), str(sqrt5)],
                check=True, capture_output=True, text=True).stdout
            return int(out.strip())

        assert run(10 ** 3) == 190950976
        return run(10 ** 14)


if __name__ == "__main__":
    print(solve())

"""Problem 952: Multiplicative order of 10^9+7 modulo (10^7)!, modulo 10^9+7.
Approach: The order modulo n! is the lcm over prime powers q^e exactly
dividing n! of the order modulo q^e. For odd q the group is cyclic, so the
order is d_q * q^t where d_q is the order modulo q (dividing q-1, found by
factoring q-1 with a smallest-prime-factor sieve and reducing) and
t = max(0, e - v_q(p^d_q - 1)) by LTE-style lifting, checked modulo q^2 and
higher powers when necessary. The 2-part is handled by the analogous LTE
formula. Tracking, for every prime ell, the maximum exponent of ell dividing
any of these orders and multiplying ell^(max exponent) modulo 1,000,000,007
gives the answer. The computation is done by an embedded C++ helper.
Answer: 794394453
Link: https://projecteuler.net/problem=952
"""
import subprocess
import tempfile
import os

_CPP = r'''
#include <bits/stdc++.h>
using namespace std;
const long long MOD=1000000007LL;
long long powmod_ll(long long a,long long e,long long mod){
 long long r=1%mod; a%=mod;
 while(e){ if(e&1) r=(__int128)r*a%mod; a=(__int128)a*a%mod; e>>=1;}
 return r;
}
using u128=unsigned __int128;
u128 mulmod128(u128 a,u128 b,u128 mod){
 u128 r=0; a%=mod;
 while(b){ if(b&1){r+=a; if(r>=mod)r-=mod;} b>>=1; if(b){a<<=1; if(a>=mod)a-=mod;} }
 return r;
}
u128 powmod_big(u128 a,long long e,u128 mod){
 u128 r=1%mod; a%=mod;
 while(e){ if(e&1) r=mulmod128(r,a,mod); a=mulmod128(a,a,mod); e>>=1;}
 return r;
}
int v2_ll(long long x){int c=0;while((x&1)==0){x>>=1;c++;}return c;}
int main(int argc,char**argv){
 long long p=atoll(argv[1]); int n=atoi(argv[2]);
 vector<int> spf(n+1,0), primes;
 for(int i=2;i<=n;i++){
   if(spf[i]==0){spf[i]=i;primes.push_back(i);}
   for(int pr:primes){ long long v=1LL*i*pr; if(v>n)break; spf[v]=pr; if(pr==spf[i])break; }
 }
 vector<int> maxExp(n+1,0);
 auto upd=[&](int prime,int e){ if(e>maxExp[prime]) maxExp[prime]=e; };
 for(int q:primes){
   long long e=0; for(long long pw=q;pw<=n;){e+=n/pw; if(pw>n/q)break; pw*=q;}
   if(q==2){
     int exp2=0;
     if(e>=2){
       if(p%4==1){ long long s=v2_ll(p-1); exp2=(int)max(0LL,e-s); }
       else { long long s=v2_ll(p-1)+v2_ll(p+1); exp2=(int)max(1LL,e-s+1); if(e==2) exp2=1; }
     }
     upd(2,exp2); continue;
   }
   if(p%q==0) continue; // order undefined if not coprime; does not occur here
   // distinct prime factors of q-1
   int x=q-1; vector<int> fac;
   while(x>1){int pr=spf[x]; fac.push_back(pr); while(x%pr==0)x/=pr;}
   long long d=q-1;
   for(int pr:fac){ while(d%pr==0 && powmod_ll(p,d/pr,q)==1) d/=pr; }
   // factor d, update max exponents
   long long y=d;
   while(y>1){int pr=spf[(int)y]; int c=0; while(y%pr==0){y/=pr;c++;} upd(pr,c);}
   // lifting exponent s=v_q(p^d-1)
   long long s=1;
   if(e>1){
     long long q2=1LL*q*q;
     if(powmod_ll(p,d,q2)==1){
       s=2;
       while(s<e){
         u128 mod=1; for(long long i=0;i<s+1;i++) mod*=q;
         if(powmod_big((u128)p,d,mod)!=1) break;
         s++;
       }
     }
   }
   long long t=e-s; if(t>0) upd(q,(int)t);
 }
 long long ans=1;
 for(int i=2;i<=n;i++) if(maxExp[i]) ans=ans*powmod_ll(i,maxExp[i],MOD)%MOD;
 cout<<ans<<"\n";
 return 0;
}
'''


def _run(p, n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.cpp")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(_CPP)
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, src],
                       check=True, capture_output=True)
        out = subprocess.run([exe, str(p), str(n)], check=True,
                             capture_output=True, text=True)
        return int(out.stdout.strip())


def solve():
    return _run(1000000007, 10000000)


if __name__ == "__main__":
    print(solve())

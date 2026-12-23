"""Project Euler 873: Words with Gaps.
https://projecteuler.net/problem=873

Summary: count words with 10^6 A's, 10^7 B's and 10^8 C's separating A/B by
at least two C's, modulo 1e9+7.
Approach: choose the A/B run structure (s A-runs, t B-runs, |s-t|<=1) in
binom(p-1,s-1)binom(q-1,t-1) ways, then distribute the C's into the p+q+1
gaps with at least two in each of the s+t-1 run-boundary gaps, giving a
binomial coefficient.  Summing the three run patterns over s uses term
recurrences with rational ratios; initial binomials are evaluated by direct
products in a C helper.  This reproduces W(2,2,4)=32 and W(4,4,44).
Answer: 735131856
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
const ll MOD=1000000007LL;
ll modpow(ll a,ll e){ll r=1;a%=MOD;if(a<0)a+=MOD;
 while(e){if(e&1)r=r*a%MOD;a=a*a%MOD;e>>=1;}return r;}
ll binom_large(ll N,ll K){
 if(K<0||K>N)return 0;
 ll num=1,den=1;
 for(ll i=1;i<=K;i++){
   num=num*((N-K+i)%MOD)%MOD;
   den=den*(i%MOD)%MOD;
 }
 return num*modpow(den,MOD-2)%MOD;
}
int main(int argc,char**argv){
 ll p=atoll(argv[1]),q=atoll(argv[2]),r=atoll(argv[3]);
 ll K=p+q,ans=0;
 /* C(r+p+q-4,K) derived from C(r+p+q-2,K) by a short ratio. */
 ll binom_m2=binom_large(r+p+q-2,K);
 ll binom_m4=binom_m2;
 {
   ll N=r+p+q-2;
   ll num=((r-2)%MOD)*((r-3)%MOD)%MOD;
   ll den=(N%MOD)*((N-1)%MOD)%MOD;
   binom_m4=binom_m4*num%MOD*modpow(den,MOD-2)%MOD;
 }
 /* s=t */
 {
   ll term=binom_m2;
   for(ll s=1;s<=p&&s<=q;s++){
     ans=(ans+2*term)%MOD;
     if(s==p||s==q)break;
     ll N=r+p+q-4*s+2;
     ll num=(p-s)%MOD*((q-s)%MOD)%MOD;
     for(int i=0;i<4;i++)num=num*((r-4*s+2-i)%MOD)%MOD;
     ll den=(s%MOD)*(s%MOD)%MOD;
     for(int i=0;i<4;i++)den=den*((N-i)%MOD)%MOD;
     term=term*num%MOD*modpow(den,MOD-2)%MOD;
   }
 }
 /* s=t+1 */
 if(p>=2){
   ll term=(p-1)%MOD*binom_m4%MOD;
   for(ll s=2;s<=p&&s-1<=q;s++){
     ans=(ans+term)%MOD;
     if(s==p||s-1==q)break;
     ll N=r+p+q-4*s+4;
     ll num=(p-s)%MOD*((q-s+1)%MOD)%MOD;
     for(int i=0;i<4;i++)num=num*((r-4*s+4-i)%MOD)%MOD;
     ll den=(s%MOD)*((s-1)%MOD)%MOD;
     for(int i=0;i<4;i++)den=den*((N-i)%MOD)%MOD;
     term=term*num%MOD*modpow(den,MOD-2)%MOD;
   }
 }
 /* t=s+1 */
 if(q>=2){
   ll term=(q-1)%MOD*binom_m4%MOD;
   for(ll s=1;s<=p&&s+1<=q;s++){
     ans=(ans+term)%MOD;
     if(s==p||s+1==q)break;
     ll N=r+p+q-4*s;
     ll num=(p-s)%MOD*((q-s-1)%MOD)%MOD;
     for(int i=0;i<4;i++)num=num*((r-4*s-i)%MOD)%MOD;
     ll den=(s%MOD)*((s+1)%MOD)%MOD;
     for(int i=0;i<4;i++)den=den*((N-i)%MOD)%MOD;
     term=term*num%MOD*modpow(den,MOD-2)%MOD;
   }
 }
 printf("%lld\n",ans);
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
    assert run_c(["2", "2", "4"]) == "32"
    assert run_c(["4", "4", "44"]) == str(13908607644 % 1_000_000_007)
    ans = int(run_c(["1000000", "10000000", "100000000"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

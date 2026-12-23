"""Sum of floors of high powers of ceil(sqrt(a)) + sqrt(a), modulo 999,999,937.

https://projecteuler.net/problem=721

Let c = ceil(sqrt(a)), x = c + sqrt(a), y = c - sqrt(a) and
d = c^2 - a = xy.  Then S_n = x^n + y^n is an integer satisfying
S_{n+2} = 2c S_{n+1} - d S_n.  For non-square a, 0 < y < 1, so
floor(x^(a^2)) = S_{a^2} - 1; for square a, y = 0 and the floor is
S_{a^2} itself.  The pair (S_k, S_{k+1}, d^k) is doubled in O(1)
using S_{2k} = S_k^2 - 2d^k and S_{2k+1} = S_k S_{k+1} - 2c d^k, so
each a costs O(log a) modular multiplications in a C helper.

Answer: 700792959
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
static const ll MOD=999999937LL;
// returns S_n = x^n+y^n mod MOD, where x+y=2c, xy=d
static ll S_val(ll n,ll c,ll d){
 // binary method maintaining (S_k,S_{k+1},d^k)
 ll Sk=2*c%MOD; // S_1, k=1
 ll Sk1=(Sk*Sk%MOD-2*(d%MOD)+MOD)%MOD; // S_2
 ll dk=d%MOD; // d^1
 // process bits of n from most significant
 int bits=63-__builtin_clzll(n);
 for(int i=bits-1;i>=0;i--){
   // double k -> 2k: S_2k=Sk^2-2dk; S_{2k+1}=Sk*Sk1-2c*dk; d^{2k}=dk^2
   ll S2k=(Sk*Sk%MOD-2*dk%MOD+MOD)%MOD;
   ll S2k1=(Sk*Sk1%MOD-2*c%MOD*dk%MOD+MOD)%MOD;
   ll d2k=dk*dk%MOD;
   if(((n>>i)&1)==0){
     Sk=S2k; Sk1=S2k1; dk=d2k;
   }else{
     // k' =2k+1: S_{k'}=S2k1; S_{k'+1}=S_{2k+2}=S_{k+1}^2-2 d^{k+1}
     // d^{k+1}=dk*d
     ll dk1=dk*(d%MOD)%MOD;
     ll S2k2=(Sk1*Sk1%MOD-2*dk1%MOD+MOD)%MOD;
     Sk=S2k1; Sk1=S2k2; dk=d2k*(d%MOD)%MOD;
   }
 }
 return Sk;
}
int main(int argc,char**argv){
 ll N=atoll(argv[1]);
 ll total=0; ll nonsquare=0;
 for(ll a=1;a<=N;a++){
   ll c=sqrtl((long double)a); while((c+1)*(c+1)<=a)c++; while(c*c>a)c--;
   if(c*c==a){ /* square, ceil = c */ }
   else c++;
   ll d=c*c-a;
   ll val=S_val(a*a,c,d);
   total+=val; if(total>= (1LL<<62)) total%=MOD;
   if(d!=0) nonsquare++;
 }
 total%=MOD;
 ll ans=(total-nonsquare)%MOD; if(ans<0)ans+=MOD;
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
    assert int(_run([1000])) == 163861845
    return int(_run([5000000]))


if __name__ == "__main__":
    print(solve())

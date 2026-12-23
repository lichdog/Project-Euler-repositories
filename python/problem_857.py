"""Project Euler 857: Beautiful Graphs.
https://projecteuler.net/problem=857

Summary: count beautiful labelled graphs on 10^7 vertices modulo 1e9+7.
Approach: green/brown edges must form disjoint cliques (a neutral path plus
a red/blue edge would make a cycle with only one of red/blue), blocks have
size at most 5 by Ramsey R(3,3)=6, and red edges go consistently from earlier
to later blocks in a total order.  With w_k the numbers of green/brown
colourings of K_k with no monochromatic triangle, w=(1,2,6,18,12) for
k=1..5, ordered block partitions give G(n)=sum_k binom(n,k)w_kG(n-k),
reproducing G(3)=24, G(4)=186 and G(15).  For g_n=G(n)/n! this is a constant
coefficient recurrence of order 5; a C helper iterates it and the factorial
to 10^7 modulo 1e9+7.
Answer: 966332096
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
const ll MOD=1000000007LL;
ll modpow(ll a,ll e){ll r=1;while(e){if(e&1)r=r*a%MOD;a=a*a%MOD;e>>=1;}return r;}
int main(int argc,char**argv){
 int N=atoi(argv[1]);
 ll w[6]={0,1,2,6,18,12};
 ll coeff[6],fact=1;
 for(int k=1;k<=5;k++){fact=fact*k%MOD;coeff[k]=w[k]*modpow(fact,MOD-2)%MOD;}
 ll g[6]={1,0,0,0,0,0}; /* ring buffer, g[n%6] current after update */
 ll factorial=1;
 for(int n=1;n<=N;n++){
   ll val=0;
   for(int k=1;k<=5&&k<=n;k++)
     val=(val+coeff[k]*g[(n-k)%6])%MOD;
   g[n%6]=val;
   factorial=factorial*n%MOD;
 }
 printf("%lld\n",g[N%6]*factorial%MOD);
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
    assert run_c(["3"]) == "24"
    assert run_c(["4"]) == "186"
    assert run_c(["15"]) == str(12472315010483328 % 1_000_000_007)
    ans = int(run_c(["10000000"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

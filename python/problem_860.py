"""Project Euler 860: Gold and Silver Coin Game.
https://projecteuler.net/problem=860

Summary: count fair sequences of 9898 two-coin stacks modulo 989898989.
Approach: a stack is a partizan component.  With Gary as Left, GG={0,1|}=2,
SS=-2, GS={0|1}=1/2 and SG={-1|0}=-1/2 (bottom coin first).  A sum is fair
exactly when its value is 0, i.e. 4(#GG-#SS)+(#GS-#SG)=0.  Counting
sequences by this weighted sum is a one-dimensional DP with steps
+4,-4,+1,-1, run in a C helper; it reproduces F(2)=4 and F(10)=63594.
Answer: 958666903
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
 int n=atoi(argv[1]);const int MOD=989898989;
 int W=8*n+1,off=4*n;
 int *dp=calloc(W,sizeof(int)),*ndp=malloc(W*sizeof(int));
 dp[off]=1;
 for(int step=0;step<n;step++){
   memset(ndp,0,W*sizeof(int));
   for(int i=off-4*step;i<=off+4*step;i++)if(dp[i]){
     int v=dp[i],*p;
     p=&ndp[i+4];*p+=v;if(*p>=MOD)*p-=MOD;
     p=&ndp[i-4];*p+=v;if(*p>=MOD)*p-=MOD;
     p=&ndp[i+1];*p+=v;if(*p>=MOD)*p-=MOD;
     p=&ndp[i-1];*p+=v;if(*p>=MOD)*p-=MOD;
   }
   int *tmp=dp;dp=ndp;ndp=tmp;
 }
 printf("%d\n",dp[off]);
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
    assert run_c(["2"]) == "4"
    assert run_c(["10"]) == "63594"
    ans = int(run_c(["9898"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

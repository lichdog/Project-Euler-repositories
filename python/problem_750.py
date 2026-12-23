"""Optimal Card Stacking.

Minimum total drag distance G(976) to combine cards labelled
1..976, initially in the order given by 3^n mod 977 at position n,
into one stack by dragging stacks onto adjacent-in-sequence stacks.

Approach: let P(k) be the initial position of label k.  A stack
containing exactly labels l..r must end at position P(r), since the
lower part l..m is dragged onto the upper part m+1..r.  Hence with
C(l,l)=0,
    C(l,r) = min_m C(l,m) + C(m+1,r) + |P(m)-P(r)|,
an interval DP evaluated in C with OpenMP over intervals of each
length.  It reproduces G(6)=8 and G(16)=47.

Answer: 160640
https://projecteuler.net/problem=750
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
static int G_of(int N){
    int *pos=malloc(sizeof(int)*(N+2));
    long long v=1;
    for(int n=1;n<=N;n++){
        v=v*3%(N+1);
        pos[v]=n;
    }
    int *C=calloc((size_t)(N+2)*(N+2),sizeof(int));
    #define AT(l,r) C[(size_t)(l)*(N+2)+(r)]
    for(int len=2;len<=N;len++){
        int lmax=N-len+1;
        #pragma omp parallel for schedule(dynamic,16)
        for(int l=1;l<=lmax;l++){
            int r=l+len-1;
            int best=1<<30;
            for(int m=l;m<r;m++){
                int d=pos[m]-pos[r]; if(d<0)d=-d;
                int val=AT(l,m)+AT(m+1,r)+d;
                if(val<best)best=val;
            }
            AT(l,r)=best;
        }
    }
    int ans=AT(1,N);
    free(pos);free(C);
    return ans;
}
int main(void){
    if(G_of(6)!=8) return 1;
    if(G_of(16)!=47) return 1;
    printf("%d\n", G_of(976));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", "-fopenmp", src,
                        "-o", exe], check=True)
        ans = int(subprocess.check_output([exe], text=True))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

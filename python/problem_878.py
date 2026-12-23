"""Count XOR-product equation solutions with k <= 10^6, b <= 10^17.

https://projecteuler.net/problem=878

Approach: in GF(2)[x] the equation is a^2 + xab + b^2 = k.
For fixed a, the two roots in b sum to xa, so from a solution
(a,b) the other root is b xor (a<<1); hence solutions with a
given k form chains ..., u_{n-1}, u_n, u_{n+1}, ... with
u_{n+1} = (u_n<<1) xor u_{n-1}, consecutive terms being the
solutions.  If b > 1024 and k <= 10^6 < 2^20, degree
considerations force deg a = deg b - 1 (for a <= b), and then
the predecessor b xor (a<<1) has smaller degree than b.
Thus every chain has a contiguous segment of pairs with both
terms <= 1024, and all other pairs are obtained by extending
the chain outwards from the two ends of that segment.
So: enumerate seed pairs a <= b <= 1024 with k <= 10^6
(513151 of them), and for each directed seed pair (first,
second) whose predecessor (first<<1) xor second exceeds 1024
-- i.e. each end of a segment, in the outward direction --
walk the chain outwards counting pairs with both terms
<= 10^17.  This counts every solution exactly once.
Check: G(1000,100) = 398.  The enumeration is done in a small
embedded C helper.

Answer: 23707109
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static u64 xmul(u64 x,u64 y){
    u64 r=0; while(y){ if(y&1) r^=x; x<<=1; y>>=1; } return r;
}
int main(int argc,char**argv){
    long long N=atoll(argv[1]), M=atoll(argv[2]);
    long long S=N<1024?N:1024;
    long long seed=0, ext=0;
    for(long long b=0;b<=S;b++){
        for(long long a=0;a<=b;a++){
            u64 K=xmul(a,a)^(xmul(a,b)<<1)^xmul(b,b);
            if(K>(u64)M) continue;
            seed++;
            for(int dir=0;dir<2;dir++){
                if(dir==1 && a==b) continue;
                long long first=dir?b:a;
                long long second=dir?a:b;
                u64 prev=((u64)first<<1)^(u64)second;
                if(prev<=1024) continue;
                u64 curr=(u64)first, pr=prev;
                while(pr<=(u64)N && curr<=(u64)N){
                    ext++;
                    u64 next_pr=(pr<<1)^curr;
                    curr=pr; pr=next_pr;
                }
            }
        }
    }
    printf("%lld\n",seed+ext);
    return 0;
}
"""


def G(n, m):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-o", exe, src],
            check=True, capture_output=True, timeout=300,
        )
        out = subprocess.run(
            [exe, str(n), str(m)], check=True, capture_output=True,
            text=True, timeout=3600,
        )
        return int(out.stdout.strip())


def solve():
    assert G(1000, 100) == 398
    return G(10**17, 10**6)


if __name__ == "__main__":
    print(solve())

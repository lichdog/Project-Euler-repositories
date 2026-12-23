"""Losing positions in a pile-splitting game.

https://projecteuler.net/problem=888

Approach: let g(n) be the Grundy value of a pile of n stones;
g(n) is the mex of g(n-1), g(n-2), g(n-4), g(n-9) and all
g(a) xor g(n-a) for 1<=a<n.  Direct computation (embedded C)
shows g(n+11060) = g(n) for 322<=n<=18940, with values in
0..10.  This persists for all larger n by strong induction:
for m>30000 the removal values at m and m-11060 agree by the
induction hypothesis, and the split-xor sets agree because
pairs with a part below 322 depend only on m mod 11060, while
pairs with both parts at least 322 realise every pair of
residues mod 11060 summing to m (since m >= 11060+2*322-1),
so that part of the set also depends only on m mod 11060.
Hence the counts c_v of pile sizes up to any N with g(n)=v are
obtained from one period.

A multiset of m piles is losing iff the xor of its Grundy
values is 0.  By the Walsh-Hadamard transform over the xor
group (Z/2)^4, the number of such multisets is
  (1/16) sum_s [t^m] (1-t)^(-C_s^+) (1+t)^(-C_s^-),
where C_s^+ (resp. C_s^-) counts pile sizes whose Grundy value
v has even (resp. odd) parity of s&v.  The coefficient is a
sum of m+1 products of two binomial coefficients, evaluated
exactly for the checks S(12,4)=204 and S(124,9)=2259208528408
and modulo 912491249 for the target.

Answer: 227429102
"""
import math
import os
import subprocess
import tempfile

MOD = 912491249

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
    const int M0=30000,T=322,P=11060;
    unsigned char *g=malloc(M0+1);
    g[0]=0;
    int rem[4]={1,2,4,9};
    for(int n=1;n<=M0;n++){
        unsigned char seen[64]={0};
        for(int i=0;i<4;i++)if(n-rem[i]>=0)seen[g[n-rem[i]]]=1;
        for(int a=1;a*2<=n;a++){
            int x=g[a]^g[n-a];
            if(x<64)seen[x]=1;
        }
        int v=0; while(v<64&&seen[v])v++;
        if(v>=16)return 2;
        g[n]=(unsigned char)v;
    }
    for(int k=T+P;k<=M0;k++)if(g[k]!=g[k-P])return 3;
    for(int arg=1;arg<argc;arg++){
        long long N=atoll(argv[arg]);
        long long counts[16]={0};
        long long direct=N<T?N:T-1;
        for(long long n=1;n<=direct;n++)counts[g[n]]++;
        if(N>=T){
            long long remaining=N-T+1;
            long long full=remaining/P, remr=remaining%P;
            for(int r=0;r<P;r++)
                counts[g[T+r]]+=full+(r<remr?1:0);
        }
        for(int v=0;v<16;v++)printf("%lld%c",counts[v],v==15?'\n':' ');
    }
    return 0;
}
"""


def grundy_counts(ns):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src],
                       check=True, capture_output=True, timeout=300)
        out = subprocess.run([exe] + [str(n) for n in ns], check=True,
                             capture_output=True, text=True, timeout=3600)
        return [[int(x) for x in line.split()]
                for line in out.stdout.strip().splitlines()]


def count_exact(counts, m):
    total = 0
    for s in range(16):
        cplus = sum(c for v, c in enumerate(counts)
                    if bin(s & v).count("1") % 2 == 0)
        cminus = sum(c for v, c in enumerate(counts)
                     if bin(s & v).count("1") % 2 == 1)
        for j in range(m + 1):
            if cminus == 0:
                b1 = 1 if j == 0 else 0
            else:
                b1 = math.comb(cminus + j - 1, j)
            if cplus == 0:
                b2 = 1 if j == m else 0
            else:
                b2 = math.comb(cplus + m - j - 1, m - j)
            total += (-1) ** j * b1 * b2
    assert total % 16 == 0
    return total // 16


def count_mod(counts, m):
    total = 0
    for s in range(16):
        cplus = sum(c for v, c in enumerate(counts)
                    if bin(s & v).count("1") % 2 == 0)
        cminus = sum(c for v, c in enumerate(counts)
                     if bin(s & v).count("1") % 2 == 1)
        # b1_j = C(cminus+j-1, j), b2_j = C(cplus+m-j-1, m-j)
        b1 = 1
        b2 = 1
        for i in range(1, m + 1):
            b2 = b2 * (cplus + i - 1) % MOD * pow(i, MOD - 2, MOD) % MOD
        for j in range(m + 1):
            term = b1 * b2 % MOD
            total = (total - term) % MOD if j % 2 else (total + term) % MOD
            if j == m:
                break
            # advance b1 to j+1 and b2 to j+1
            if cminus == 0:
                b1 = 0
            else:
                b1 = b1 * (cminus + j) % MOD * pow(j + 1, MOD - 2, MOD) % MOD
            b2 = (b2 * (m - j) % MOD
                  * pow(cplus + m - j - 1, MOD - 2, MOD) % MOD)
    return total * pow(16, MOD - 2, MOD) % MOD


def solve():
    counts12, counts124, counts_target = grundy_counts(
        [12, 124, 12491249])
    assert count_exact(counts12, 4) == 204
    assert count_exact(counts124, 9) == 2259208528408
    return count_mod(counts_target, 1249)


if __name__ == "__main__":
    print(solve())

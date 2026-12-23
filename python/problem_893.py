"""Sum of minimum matchstick costs M(n) for n = 1..10^6.

https://projecteuler.net/problem=893

Approach: digit costs are 6,2,5,5,4,5,6,3,7,6 for 0..9 and
each operator costs 2.  Let P(n) be the cheapest product-only
expression (a decimal number, or a product of such), so
P(n) = min(digit cost, min over factorisations P(a)+P(b)+2);
this is computed for all n <= 10^6 by a sieve-like DP in an
embedded C helper (distributing from the larger factor, which
is already final).  A general expression is a sum of product
terms t_i, with cost sum P(t_i) + 2*(#terms-1); writing
Q(t)=P(t)+2 and F(n)=M(n)+2 gives F(n) = min over term
multisets summing to n of sum Q(t_i).
Split terms at B=200.  First, DP using only the single term
t=n and terms t<=B gives an upper bound F(n) <= 37 for all n.
A term t>B has Q(t) >= 9 (equality only for t=711), so an
expression using only large terms that could beat that bound
has total Q-cost at most 36 and at most four terms, the
four-term case being 711+711+711+711.  All two- and
three-large-term sums
are enumerated by cost layer: for each q, A_q = {t>B: Q(t)=q}
is a bitset, and sumsets A_{q1}+A_{q2} (resp. triples) are
computed by OR-ing shifted bitsets; this yields the best
all-large-term value F0(n) (including the single term).
Finally the C helper closes F0 under adding small terms,
F(n) = min(F0(n), min_{t<=B} F(n-t)+Q(t)), which captures
every expression containing a small term by removing one such
term last.  Checks: M(28)=9 and T(100)=916.

Answer: 26688208
"""
import os
import subprocess
import tempfile

import numpy as np

N = 10 ** 6
B = 200

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N=1000000, B=200;
static unsigned char *compute_P(void){
    int dcost[10]={6,2,5,5,4,5,6,3,7,6};
    unsigned char *P=malloc(N+1);
    for(int n=1;n<=N;n++){int x=n,s=0;while(x){s+=dcost[x%10];x/=10;}P[n]=s;}
    for(int n=2;n<=N;n++){
        int bmax=N/n; if(bmax>n)bmax=n;
        for(int b=2;b<=bmax;b++){
            int m=n*b; int c=P[n]+P[b]+2;
            if(c<P[m])P[m]=c;
        }
    }
    return P;
}
int main(int argc,char**argv){
    if(strcmp(argv[1],"P")==0){
        unsigned char *P=compute_P();
        FILE*f=fopen(argv[2],"wb"); fwrite(P,1,N+1,f); fclose(f);
        /* restricted DP: single term + small terms, for upper bound */
        int *F=malloc((N+1)*sizeof(int)); F[0]=0; int mx=0;
        for(int n=1;n<=N;n++){
            int best=P[n]+2;
            int tmax=n<B?n:B;
            for(int t=1;t<=tmax;t++){int c=F[n-t]+P[t]+2; if(c<best)best=c;}
            F[n]=best; if(best>mx)mx=best;
        }
        printf("%d\n",mx);
        return 0;
    }else{ /* close Ppath F0path */
        unsigned char *P=malloc(N+1);
        FILE*f=fopen(argv[2],"rb");
        if(fread(P,1,N+1,f)!=(size_t)(N+1))return 1; fclose(f);
        int *F=malloc((N+1)*sizeof(int));
        f=fopen(argv[3],"rb");
        if(fread(F,sizeof(int),N+1,f)!=(size_t)(N+1))return 1; fclose(f);
        F[0]=0;
        for(int n=1;n<=N;n++){
            int best=F[n];
            int tmax=n<B?n:B;
            for(int t=1;t<=tmax;t++){int c=F[n-t]+P[t]+2; if(c<best)best=c;}
            F[n]=best;
        }
        long long sum=0,sum100=0;
        for(int n=1;n<=N;n++){sum+=F[n]-2; if(n<=100)sum100+=F[n]-2;}
        printf("%lld %lld %d\n",sum,sum100,F[28]-2);
        return 0;
    }
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        ppath = os.path.join(td, "P.bin")
        f0path = os.path.join(td, "F0.bin")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src],
                       check=True, capture_output=True, timeout=300)
        out = subprocess.run([exe, "P", ppath], check=True,
                             capture_output=True, text=True, timeout=3600)
        max_restricted = int(out.stdout.strip())
        assert max_restricted <= 37

        P = np.fromfile(ppath, dtype=np.uint8)
        assert len(P) == N + 1
        # large terms have Q >= 9
        assert int(P[B + 1:].min()) + 2 >= 9

        A = {}
        Alist = {}
        for q in range(9, 28):
            ts = np.where(P == q - 2)[0]
            ts = ts[(ts > B) & (ts <= N)]
            Alist[q] = ts
            bits = 0
            for t in ts:
                bits |= 1 << int(t)
            A[q] = bits

        F0 = P.astype(np.int32) + 2
        F0[0] = 0
        mask_all = (1 << (N + 1)) - 1

        def update(bits, cost):
            bits &= mask_all
            by = bits.to_bytes((N + 8) // 8, "little")
            arr = np.unpackbits(np.frombuffer(by, dtype=np.uint8),
                                bitorder="little")[:N + 1]
            idx = np.where(arr)[0]
            better = cost < F0[idx]
            F0[idx[better]] = cost

        # two large terms, total cost <= 36
        for q1 in range(9, 19):
            for q2 in range(q1, 37 - q1):
                if q2 > 27:
                    continue
                bits = 0
                for t in Alist[q1]:
                    bits |= A[q2] << int(t)
                update(bits, q1 + q2)
        # three large terms, total cost <= 36
        for q1 in range(9, 13):
            for q2 in range(q1, 37 - q1 - 9):
                for q3 in range(q2, 37 - q1 - q2):
                    if q3 > 27:
                        continue
                    if len(Alist[q2]) <= len(Alist[q3]):
                        bits23 = 0
                        for t in Alist[q2]:
                            bits23 |= A[q3] << int(t)
                    else:
                        bits23 = 0
                        for t in Alist[q3]:
                            bits23 |= A[q2] << int(t)
                    bits = 0
                    for t in Alist[q1]:
                        bits |= bits23 << int(t)
                    update(bits, q1 + q2 + q3)

        # four large terms: only 711+711+711+711 has cost <= 36
        if F0[2844] > 36:
            F0[2844] = 36

        F0.astype(np.int32).tofile(f0path)
        out = subprocess.run([exe, "close", ppath, f0path], check=True,
                             capture_output=True, text=True, timeout=3600)
        total, t100, m28 = map(int, out.stdout.split())
        assert t100 == 916
        assert m28 == 9
        return total


if __name__ == "__main__":
    print(solve())

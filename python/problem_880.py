"""Sum of |x|+|y| over nested radical pairs with |y| <= 10^15.

https://projecteuler.net/problem=880

Approach: write alpha = A+B+C with A,B,C the real cube roots of
integers a,b,c, so alpha^2 is the sum of the two cube roots.
In the Kummer extension obtained by adjoining cube roots of
primes, A,B,C are monomials; their exponent vectors modulo 3
must lie in arithmetic progression, for otherwise alpha^2
would have more than two monomial terms.  Writing the three
groups of terms in alpha^2, exactly one group must cancel
(the other possibilities give alpha a single cube root, which
is excluded since x/y is not a rational cube).  Thus, after
permuting a,b,c, D^2+8PQ=0 where (D,P,Q) is a permutation of
(a,b,c), and the two remaining groups give
    x = (P-D)^3/P,   y = (Q-D)^3/Q.
Put s=D/P=p/q in lowest terms (q>0).  Then P=qk, D=pk for some
k; integrality of x gives q | k^2 and integrality of
Q=-D^2/(8P) gives 8q | p^2 k, whence q | k, say k=qn with
8 | p^2 n.  Substituting gives the parametrisation
    x = q n^2 (q-p)^3,
    y = p n^2 (p+8q)^3 / 64,
with p,q coprime, p not in {0,q,-8q}, n>=1, 8 | p^2 n.
Conversely every such tuple gives a nested radical pair.
The monomial expansion of alpha shows the triple {A,B,C} is
unique up to order and sign, so each pair arises from exactly
two tuples (the two orders of P,Q, with sign chosen so P>0).
Also x/y = (64q/p) * ((q-p)/(p+8q))^3, so x/y is a rational
cube iff q and |p| are both perfect cubes; those tuples are
excluded.  Summing |x|+|y| over all tuples with |x|,|y|<=10^15
(the sum over n for fixed p,q is a sum of squares) and halving
gives H(10^15); the enumeration over p,q is done in a small
embedded C helper.  Check: the same computation with
N=1000 gives H(1000)=2535.

Answer: 522095328
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef __int128 i128;
static long long llgcd(long long a,long long b){
    if(a<0)a=-a; while(b){long long t=a%b;a=b;b=t;} return a;
}
static long long modinv(long long a,long long mod){
    long long b=mod,x0=1,x1=0;
    while(b){long long qq=a/b;long long t=a-qq*b;a=b;b=t;
             t=x0-qq*x1;x0=x1;x1=t;}
    return (x0%mod+mod)%mod;
}
int main(int argc,char**argv){
    long long N=atoll(argv[1]);
    long long MOD=1031LL*1031*1031+2;
    long long inv6=modinv(6,MOD), inv64=modinv(64,MOD), inv2=(MOD+1)/2;
    int LIM=200000; char *iscube=calloc(LIM+1,1);
    for(long long i=1;i*i*i<=LIM;i++) iscube[i*i*i]=1;
    unsigned long long sum_mod=0;
    long long tuples=0,pq=0;
    long long qmax=pow(8.0*(double)N,0.25)+2;
    #pragma omp parallel for schedule(dynamic,16) reduction(+:tuples,pq,sum_mod)
    for(long long q=1;q<=qmax;q++){
        long long D=pow((double)N/q,1.0/3.0);
        while((i128)(D+1)*(D+1)*(D+1)*q<=N) D++;
        while((i128)D*D*D*q>N) D--;
        long long pmin=q-D, pmax=q+D;
        if(pmin<-30000) pmin=-30000;
        if(pmax>20000) pmax=20000;
        for(long long p=pmin;p<=pmax;p++){
            if(p==0||p==q||p==-8*q) continue;
            long long t=p+8*q;
            i128 cy_num=(i128)p*t*t*t;
            i128 acy=cy_num>=0?cy_num:-cy_num;
            if(acy>64*(i128)N) continue;
            if(llgcd(p,q)!=1) continue;
            pq++;
            if(q<=LIM && llabs(p)<=LIM && iscube[q] && iscube[llabs(p)])
                continue; /* x/y is a rational cube */
            long long dx=q-p;
            i128 cx=(i128)q*dx*dx*dx;
            i128 acx=cx>=0?cx:-cx;
            double cmax=fmax((double)acx,(double)acy/64.0);
            long long nmax=sqrt((double)N/cmax);
            while((i128)(nmax+1)*(nmax+1)*acx<=N &&
                  (i128)(nmax+1)*(nmax+1)*acy<=64*(i128)N) nmax++;
            while(nmax>0 && ((i128)nmax*nmax*acx>N ||
                  (i128)nmax*nmax*acy>64*(i128)N)) nmax--;
            long long n0=8/llgcd(p*p,8);
            long long M=nmax/n0;
            if(M<=0) continue;
            tuples+=M;
            long long coeff_mod=
                (long long)(((64*acx+acy)%MOD)*inv64%MOD);
            long long sum_m2=(long long)(
                ((i128)(M%MOD)*((M+1)%MOD)%MOD)*((2*M+1)%MOD)%MOD
                *inv6%MOD);
            sum_mod += (unsigned long long)(
                (i128)coeff_mod*(n0*n0%MOD)%MOD*sum_m2%MOD);
            if(sum_mod>4000000000000000000ULL) sum_mod%=MOD;
        }
    }
    printf("%lld\n",(long long)((sum_mod%MOD)*inv2%MOD));
    return 0;
}
"""


def H_mod(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-fopenmp", "-o", exe, src, "-lm"],
            check=True, capture_output=True, timeout=300,
        )
        out = subprocess.run(
            [exe, str(n)], check=True, capture_output=True,
            text=True, timeout=3600,
        )
        return int(out.stdout.strip())


def solve():
    assert H_mod(1000) == 2535
    return H_mod(10**15)


if __name__ == "__main__":
    print(solve())

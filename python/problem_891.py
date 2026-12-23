"""Count ambiguous moments of a clock with identical hands.

https://projecteuler.net/problem=891

Approach: measure time by u = t/12 in [0,1), t in hours.  The
three hands are at positions V_i*u (mod 1) with
V = (1, 12, 720) revolutions per 12 hours.  The moment u is
ambiguous if for some u' != u, some rotation phi and some
permutation pi of the hands,
    V_{pi(i)} u' = V_i u + phi   (mod 1)   for i = 0,1,2.
Subtracting the i=0 equation eliminates phi and gives two
linear equations with integer coefficients,
    alpha_i u' - a_i u = n_i   (i=1,2),
where a = (11, 719), alpha_i = V_{pi(i)} - V_{pi(0)} and the
n_i are integers in explicit bounded ranges.  For the identity
permutation this forces u'=u; for each of the other five
permutations the determinant is nonzero, so each pair (n_1,n_2)
gives at most one rational pair (u,u'), and u is ambiguous
exactly when one of these solutions has 0<=u,u'<1 and u'!=u.
An embedded C helper enumerates all cases, reduces each u to
lowest terms, and counts distinct values.  Checks: 1:30 and
7:30 are ambiguous, while 0:00, 3:00 and 9:00 are not.

Answer: 1541414
"""
import itertools
import os
import subprocess
import tempfile
from fractions import Fraction

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int cmp64(const void*a,const void*b){
    uint64_t x=*(uint64_t*)a,y=*(uint64_t*)b;
    return (x>y)-(x<y);
}
static long long llgcd(long long a,long long b){
    if(a<0)a=-a; if(b<0)b=-b;
    while(b){long long t=a%b;a=b;b=t;} return a;
}
int main(void){
    int V[3]={1,12,720};
    int a[2]={11,719};
    size_t cap=1<<22,len=0;
    uint64_t *keys=malloc(cap*sizeof(uint64_t));
    int perm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    for(int pi=1;pi<6;pi++){
        int alpha[2];
        for(int i=0;i<2;i++)alpha[i]=V[perm[pi][i+1]]-V[perm[pi][0]];
        long long D=-719LL*alpha[0]+11LL*alpha[1];
        if(D==0)continue;
        int lo[2],hi[2];
        for(int i=0;i<2;i++){
            lo[i]=(alpha[i]<0?alpha[i]:0)-a[i];
            hi[i]=(alpha[i]>0?alpha[i]:0);
        }
        for(int n1=lo[0]+1;n1<hi[0];n1++){
            for(int n2=lo[1]+1;n2<hi[1];n2++){
                long long unum=-(long long)alpha[1]*n1+(long long)alpha[0]*n2;
                long long upnum=-719LL*n1+11LL*n2;
                long long den=D;
                if(den<0){den=-den;unum=-unum;upnum=-upnum;}
                if(unum<0||unum>=den)continue;
                if(upnum<0||upnum>=den)continue;
                if(unum==upnum)continue;
                long long g=llgcd(unum,den);
                uint64_t key=((uint64_t)(unum/g)<<32)|(uint64_t)(den/g);
                if(len==cap){cap*=2;keys=realloc(keys,cap*sizeof(uint64_t));}
                keys[len++]=key;
            }
        }
    }
    qsort(keys,len,sizeof(uint64_t),cmp64);
    long long count=0;
    for(size_t i=0;i<len;i++)if(i==0||keys[i]!=keys[i-1])count++;
    printf("%lld\n",count);
    return 0;
}
"""


def is_ambiguous(u):
    """Direct check for a specific u = t/12, as a Fraction."""
    V = [1, 12, 720]
    a = [11, 719]
    for perm in itertools.permutations(range(3)):
        if perm == (0, 1, 2):
            continue
        alpha = [V[perm[i + 1]] - V[perm[0]] for i in range(2)]
        # alpha_i u' - a_i u must be an integer; solve from a nonzero alpha
        for i in range(2):
            if alpha[i] == 0:
                continue
            # u' = (n + a_i u)/alpha_i for integer n; bound n crudely
            for n in range(-2000, 2001):
                up = Fraction(n, 1) + a[i] * u
                up /= alpha[i]
                if not (0 <= up < 1) or up == u:
                    continue
                if all((alpha[j] * up - a[j] * u).denominator == 1
                       for j in range(2)):
                    return True
            break
    return False


def solve():
    assert is_ambiguous(Fraction(1, 8))    # 1:30
    assert is_ambiguous(Fraction(5, 8))    # 7:30
    assert not is_ambiguous(Fraction(0))   # 0:00
    assert not is_ambiguous(Fraction(1, 4))  # 3:00
    assert not is_ambiguous(Fraction(3, 4))  # 9:00
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src],
                       check=True, capture_output=True, timeout=300)
        out = subprocess.run([exe], check=True, capture_output=True,
                             text=True, timeout=3600)
        return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

"""Problem 924: Sum of next digit permutations of a doubly exponential sequence.
Approach: Write B(a_n) = a_n + d_n.  The sum of a_n modulo 10^9+7 is obtained
from the eventual cycle of x -> x^2+2 modulo 10^9+7.  For n > 10 the
difference d_n is determined by the last 11 digits of a_n (the embedded C
helper checks that the next-permutation pivot always lies within those digits
on the cycle of x -> x^2+2 modulo 10^11, whose period it finds by Floyd's
algorithm), so the sum of d_n over the remaining range follows from one period.
Answer: 811141860
Link: https://projecteuler.net/problem=924
"""
import os
import subprocess
import tempfile

MOD = 1_000_000_007
C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long ull;
typedef __int128 i128;
static const ull MOD10=100000000000ULL;
static ull step(ull x){ return (ull)(((i128)x*x+2)%MOD10); }
static long long diff_from_last10(ull x,int *ok){
 int r[16];
 for(int i=0;i<11;i++){r[i]=x%10;x/=10;}
 int pivot=-1;
 for(int i=1;i<11;i++){
   if(r[i]<r[i-1]){pivot=i;break;}
 }
 if(pivot<0){*ok=0;return 0;}
 *ok=1;
 // digits left to right length pivot+1: d[0]=r[pivot],...,d[pivot]=r[0]
 int d[16];
 for(int i=0;i<=pivot;i++)d[i]=r[pivot-i];
 long long oldv=0; for(int i=0;i<=pivot;i++)oldv=oldv*10+d[i];
 // next permutation
 int i=pivot-1; while(i>=0&&d[i]>=d[i+1])i--;
 // i should be0
 int j=pivot; while(d[j]<=d[i])j--;
 int t=d[i];d[i]=d[j];d[j]=t;
 // reverse suffix i+1..
 for(int a=i+1,b=pivot;a<b;a++,b--){t=d[a];d[a]=d[b];d[b]=t;}
 long long newv=0; for(int k=0;k<=pivot;k++)newv=newv*10+d[k];
 return newv-oldv;
}
int main(){
 // Floyd
 ull tort=step(0), hare=step(step(0));
 while(tort!=hare){tort=step(tort);hare=step(step(hare));}
 ull mu=0; tort=0;
 while(tort!=hare){tort=step(tort);hare=step(hare);mu++;}
 ull lam=1; hare=step(tort);
 while(tort!=hare){hare=step(hare);lam++;}
 
 // iterate n=0..mu+lam-1, store cycle diffs
 long long *cycle=malloc(lam*sizeof(long long));
 ull x=0; int bad=0;
 for(ull n=0;n<mu+lam;n++){
   if(n>=mu){
     int ok; long long d=diff_from_last10(x,&ok);
     if(!ok)bad++;
     cycle[n-mu]=d;
   }
   x=step(x);
 }
 if(bad){fprintf(stderr,"bad residues\n");return 1;}
 // sum diff n=11..1e16 modulo 1000000007, also print cycle sum
 const long long MOD=1000000007LL;
 i128 cycle_sum=0; for(ull i=0;i<lam;i++)cycle_sum+=cycle[i];
 
 ull N=10000000000000000ULL;
 ull start=11;
 i128 total=0;
 // assume start>=mu
 ull first_index=(start-mu)%lam;
 ull count=N-start+1;
 ull full=count/lam; int rem=count%lam;
 total+=cycle_sum*full;
 for(int i=0;i<rem;i++)total+=cycle[(first_index+i)%lam];
 printf("%lld\n",(long long)(total%MOD));
 return 0;
}

"""


def _next_permutation(x):
    s = list(str(x))
    i = len(s) - 2
    while i >= 0 and s[i] >= s[i + 1]:
        i -= 1
    if i < 0:
        return 0
    j = len(s) - 1
    while s[j] <= s[i]:
        j -= 1
    s[i], s[j] = s[j], s[i]
    s[i + 1 :] = sorted(s[i + 1 :])
    return int("".join(s))


def _sum_a(N):
    seen = {}
    vals = []
    a = 0
    while a not in seen:
        seen[a] = len(vals)
        vals.append(a)
        a = (a * a + 2) % MOD
    mu = seen[a]
    lam = len(vals) - mu
    if N < mu:
        return sum(vals[1 : N + 1]) % MOD
    total = sum(vals[1:mu])
    cycle = vals[mu:]
    count = N - mu + 1
    total += sum(cycle) * (count // lam) + sum(cycle[: count % lam])
    return total % MOD


def solve():
    N = 10**16
    a = 0
    diff_small = 0
    for _ in range(10):
        a = a * a + 2
        diff_small += _next_permutation(a) - a
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "diff.c")
        exe = os.path.join(tmp, "diff")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    diff_large = int(out.stdout.strip())
    return (_sum_a(N) + diff_small + diff_large) % MOD


if __name__ == "__main__":
    print(solve())

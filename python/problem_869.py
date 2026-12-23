"""Project Euler 869: Prime Guessing.
https://projecteuler.net/problem=869

Summary: expected optimal bit-guessing score for a random prime up to 10^8.
Approach: feedback reveals each bit, so at depth i the player knows the lower
i bits and that the prime is at least 2^i; guessing the majority next bit is
optimal and future play is independent.  Hence the expected score is
(1/pi(N)) sum over i and lower-bit residues of max(count of primes with next
bit 0, count with next bit 1), excluding the prime equal to the residue
itself when it is below 2^i.  A C helper sieves to 10^8 and counts residues
modulo 2^(i+1) for each i, reproducing E(10)=2 and E(30)=2.9.
Answer: 14.97696693
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
 int N=atoi(argv[1]);
 unsigned char *isprime=malloc(N+1);
 memset(isprime,1,N+1);isprime[0]=isprime[1]=0;
 for(int i=2;(long long)i*i<=N;i++)if(isprime[i])
   for(int j=i*i;j<=N;j+=i)isprime[j]=0;
 int *primes=malloc((N/10+100)*sizeof(int));int npr=0;
 for(int i=2;i<=N;i++)if(isprime[i])primes[npr++]=i;
 long long total=0;
 for(int i=0;(1LL<<i)<=N;i++){
   long long block=1LL<<(i+1);
   if(block<=2000000){
     int *cnt=calloc(block,sizeof(int));
     int mask=(int)block-1;
     for(int j=0;j<npr;j++)cnt[primes[j]&mask]++;
     for(long long a=0;a<block/2;a++){
       int c0=cnt[a]-(i>0&&a<=N?isprime[a]:0);
       int c1=cnt[a+block/2];
       total+=c0>c1?c0:c1;
     }
     free(cnt);
   }else{
     /* Each residue class contains at most three primes here. */
     unsigned char *cnt=calloc(block,1);
     long long mask=block-1;
     for(int j=0;j<npr;j++)cnt[primes[j]&mask]++;
     for(long long a=0;a<block/2;a++){
       int c0=cnt[a]-(a<=N?isprime[a]:0);
       int c1=cnt[a+block/2];
       total+=c0>c1?c0:c1;
     }
     free(cnt);
   }
 }
 printf("%lld %d %.10f\n",total,npr,(double)total/npr);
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
    assert run_c(["10"]).endswith("2.0000000000")
    assert run_c(["30"]).endswith("2.9000000000")
    ans = f"{float(run_c(['100000000']).split()[-1]):.8f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

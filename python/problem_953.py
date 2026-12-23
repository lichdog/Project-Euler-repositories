"""Problem 953: Sum of losing Factorisation Nim positions up to 10^14, mod 10^9+7.

Approach: The Nim piles are the prime factors of n with multiplicity, so n is
losing iff the xor of the primes occurring to an odd power is 0. Writing
n = k*t^2 with k squarefree, this means the xor of the prime divisors of k
is 0, and S(N) = sum over such k<=N of k * (1^2+...+floor(sqrt(N/k))^2).
The k=1 term is handled directly. For k>1, remove its largest prime factor
P: the remaining squarefree prefix m has prime factors in increasing order,
xor(m) = P must be prime and larger than every prime factor of m, and
m*P <= N. (P < 2^24: otherwise m <= N/P < 6*10^6, but xor(m) = P >= 2^24
forces a prime factor of m of size at least 2^23, and m composite then gives
m >= 2^24, a contradiction.) An embedded C helper enumerates all such
prefixes by DFS over increasing primes. Pruning: extending m by a prime q
forces a further prime factor > q, so prod*q^2 < N is necessary; also the
number of odd prime factors of k is even, which fixes the parity of the
number t of primes still to be added to m before the final P, and if t >= 2
is forced then prod*last^3 < N is necessary (three further prime factors,
each > last). The DFS is split into independent tasks (first prime odd, or
first two primes 2<q) and run with OpenMP when available.
Answer: 176907658
Link: https://projecteuler.net/problem=953
"""
import os
import subprocess
import tempfile

_C = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
static unsigned char *is_composite;
static int *primes; int nprimes=0;
static long long N;
static const long long MOD=1000000007LL;
static long long S2mod(long long t){
  __int128 v=(__int128)t*(t+1)*(2*t+1)/6;
  return (long long)(v%MOD);
}
static long long dfs(long long prod,int x,int start,int size,int has2){
  long long ans=0;
  int last=start>0?primes[start-1]:1;
  if(size>=2 && x>last && x<16777216 && !is_composite[x]
     && (__int128)prod*x<=N){
    long long k=prod*(long long)x;
    long long t=(long long)sqrt((long double)N/(long double)k);
    while((__int128)(t+1)*(t+1)*k<=N) t++;
    while((__int128)t*t*k>N) t--;
    ans=(k%MOD)*S2mod(t)%MOD;
  }
  /* parity of the number t>=1 of primes still to add before the final P:
     total prime count size+t+1 is odd iff has2 (odd prime factors of k
     come in even number). */
  int t_parity = ((has2?1:0) - (size+1)) & 1;
  if(t_parity==0){
    /* t>=2 forced: k > prod*last^3 */
    if((__int128)prod*last*last*last>=N) return ans;
  }
  for(int i=start;i<nprimes;i++){
    long long q=primes[i];
    if((__int128)prod*q*q>=N) break;
    ans+=dfs(prod*q,x^(int)q,i+1,size+1,has2||q==2);
    if(ans>=(1LL<<62)) ans%=MOD;
  }
  return ans%MOD;
}
typedef struct { long long prod; int x; int start; int size; int has2; } Task;
int main(int argc,char**argv){
  N=atoll(argv[1]);
  int LIM=16777216;
  is_composite=calloc(LIM,1); primes=malloc(1100000*sizeof(int));
  for(int i=2;i<LIM;i++) if(!is_composite[i]){
    primes[nprimes++]=i;
    if((long long)i*i<LIM)
      for(long long j=1LL*i*i;j<LIM;j+=i) is_composite[j]=1;
  }
  long long t0=(long long)sqrt((long double)N);
  while((t0+1)*(t0+1)<=N) t0++;
  while(t0*t0>N) t0--;
  long long ans=S2mod(t0); /* k=1 */
  Task *tasks=malloc(700000*sizeof(Task)); int ntasks=0;
  for(int i=0;i<nprimes;i++){
    long long p=primes[i];
    if(p==2){
      for(int j=1;j<nprimes;j++){
        long long q=primes[j];
        if((__int128)2*q*q>=N) break;
        tasks[ntasks++]=(Task){2*q,2^(int)q,j+1,2,1};
      }
    }else{
      if((__int128)p*p*p>=N) break;
      tasks[ntasks++]=(Task){p,(int)p,i+1,1,0};
    }
  }
  #pragma omp parallel for reduction(+:ans) schedule(dynamic,1)
  for(int i=0;i<ntasks;i++){
    ans+=dfs(tasks[i].prod,tasks[i].x,tasks[i].start,tasks[i].size,tasks[i].has2);
  }
  printf("%lld\n",ans%MOD);
  return 0;
}
"""


def _compile(td):
    src = os.path.join(td, "solve953.c")
    exe = os.path.join(td, "solve953")
    with open(src, "w") as f:
        f.write(_C)
    for extra in (["-fopenmp"], []):
        try:
            subprocess.run(
                ["gcc", "-O3", "-march=native", *extra, "-o", exe, src, "-lm"],
                check=True, capture_output=True, text=True)
            return exe
        except subprocess.CalledProcessError:
            continue
    raise RuntimeError("could not compile C helper")


def solve():
    with tempfile.TemporaryDirectory() as td:
        exe = _compile(td)

        def S_mod(n):
            out = subprocess.run([exe, str(n)], check=True,
                                 capture_output=True, text=True)
            return int(out.stdout.strip())

        assert S_mod(10) == 14
        assert S_mod(100) == 455
        assert S_mod(1000) == 12042
        return S_mod(10 ** 14)


if __name__ == "__main__":
    print(solve())

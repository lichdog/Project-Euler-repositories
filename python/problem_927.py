"""Problem 927: Sum of integers dividing some term of every prime-ary tree count.
Approach: Modulo m the count satisfies x -> 1+x^ell starting from 1, and m is
good iff this hits 0 for every prime ell.  By the Chinese remainder theorem
and synchronising hitting times, m is good iff every prime-power divisor is
good.  For a prime r and ell coprime to r-1, x -> 1+x^ell is a bijection of
the field whose unique preimage of 1 is 0, so the orbit of 1 always reaches
0; thus a prime r is good iff the iteration hits 0 for each prime divisor
ell of r-1 (in particular r=2 or r=1 mod 4).  An embedded C helper screens
all such primes up to 10^7.  Every prime power r^e with e>=2 and r good
already fails for ell=2, checked directly below, so the good integers are
exactly the squarefree products of the good primes; sum those up to 10^7.
This gives R(20)=18 and R(1000)=2089 as required.
Answer: 207282955
Link: https://projecteuler.net/problem=927
"""
import subprocess, tempfile, os

C_CODE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static inline uint32_t mod_reduce(uint64_t val,uint32_t q,uint64_t mu){
 uint64_t qhat=(uint64_t)(((unsigned __int128)val*mu)>>64);
 uint64_t r=val-qhat*q;
 while(r>=q)r-=q;
 return (uint32_t)r;
}
static uint32_t powmod(uint32_t x,int e,uint32_t q,uint64_t mu){
 uint64_t y=1,b=x;
 while(e){if(e&1)y=mod_reduce(y*b,q,mu); b=mod_reduce(b*b,q,mu); e>>=1;}
 return (uint32_t)y;
}
static int *vis;
static int stamp_counter=1;
static int hits(int r,int ell){
 uint64_t mu=(uint64_t)(((unsigned __int128)1<<64)/r);
 int stamp=stamp_counter++;
 uint32_t x=1%r;
 while(x!=0){
  if(vis[x]==stamp)return 0;
  vis[x]=stamp;
  uint32_t y=(ell==2)?mod_reduce((uint64_t)x*x,r,mu):powmod(x,ell,r,mu);
  x=y+1; if(x==(uint32_t)r)x=0;
 }
 return 1;
}
int main(int argc,char**argv){
 int N=atoi(argv[1]);
 int *spf=calloc(N+1,sizeof(int));
 int *primes=malloc((N/10+100)*sizeof(int)); int pcnt=0;
 for(int i=2;i<=N;i++){
  if(!spf[i]){spf[i]=i;primes[pcnt++]=i;}
  for(int j=0;j<pcnt && primes[j]<=spf[i] && (long long)i*primes[j]<=N;j++)spf[i*primes[j]]=primes[j];
 }
 vis=calloc(N+1,sizeof(int));
 for(int idx=0;idx<pcnt;idx++){
  int r=primes[idx];
  if(r>2 && (r%4)!=1)continue;
  int tmp=r-1; int fac[16];int nf=0;
  while(tmp>1){int p=spf[tmp];fac[nf++]=p;while(tmp%p==0)tmp/=p;}
  int ok=1;
  for(int i=nf-1;i>=0;i--){if(!hits(r,fac[i])){ok=0;break;}}
  if(ok)printf("%d\n",r);
 }
 return 0;
}

'''


def _hits(m, ell):
    x = 1 % m
    seen = set()
    while x not in seen:
        if x == 0:
            return True
        seen.add(x)
        x = (1 + pow(x, ell, m)) % m
    return x == 0


def solve():
    limit = 10_000_000
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run([exe, str(limit)], check=True,
                             capture_output=True, text=True)
    good_primes = [int(x) for x in out.stdout.split()]
    # No prime power r^e (e >= 2) of a good prime is good: each fails ell=2.
    for r in good_primes:
        q = r * r
        while q <= limit:
            assert not _hits(q, 2), (r, q)
            if q > limit // r:
                break
            q *= r
    total = 0
    # Sum squarefree products of good primes not exceeding the limit.
    def dfs(i, prod):
        nonlocal total
        if i == len(good_primes):
            total += prod
            return
        dfs(i + 1, prod)
        if prod <= limit // good_primes[i]:
            dfs(i + 1, prod * good_primes[i])

    dfs(0, 1)
    return total


if __name__ == "__main__":
    print(solve())

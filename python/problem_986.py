"""Problem 986: Sum of G(c,d) for 1 <= c,d <= 160, where G(c,d) is the maximum
number of tokens that can be gathered into one square.

Approach: Reverse the move. Gathering N tokens at a target square and then
splitting pairs backwards: 2 tokens at distance s from the target came from
1 token at distance s+d and 1 at distance s+c+d. Scanning s = 0,1,2,...
with m_0 = N and m_s = floor(m_{s-d}/2) + floor(m_{s-c-d}/2) (terms with
negative index are 0) is therefore forced: floor(m_s/2) pairs split onwards
and the leftover m_s mod 2 must be supplied by the initial token at that
square. Hence N is feasible iff m_s <= 1 for all large s. The scan decides
feasibility finitely: if some c+d consecutive values are all <= 1 then all
later values are 0 (feasible), and if some c+d consecutive values are all
>= 2 then every later value is >= 2 by induction (infeasible); one of the
two must occur for the forced scan (this is the usual termination criterion
for the splitting process: it either reaches all-distinct positions or
keeps at least two tokens in every window of length c+d forever).
Feasibility is monotone in N, so G(c,d) is found by binary search. Also
G(kc,kd) = G(c,d) (restrict to squares divisible by k), so only coprime
pairs matter, with multiplicity floor(160/max(c,d)).

To avoid binary-searching every pair, the code uses the candidate
G(c,d) = G(1, d + floor((c-1)/2)) for coprime c,d with d > 1 (G(c,1) is
binary-searched directly), and then verifies the candidate for every
coprime pair by checking feasibility of the candidate and infeasibility of
candidate+1; any mismatch would be corrected by binary search. The embedded
C helper does all of this with OpenMP when available.
Answer: 15418494040
Link: https://projecteuler.net/problem=986
"""
import os
import subprocess
import tempfile

_C = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int feas(int c,int d,int M){
  int a=d,b=c+d,S=1; while(S<=b)S*=2; int mask=S-1;
  int buf[512]; memset(buf,0,S*sizeof(int)); buf[0]=M;
  long t=1; long next_check=b+1;
  for(;;){
    while(t<next_check){
      long chunk=a;
      if(chunk>next_check-t)chunk=next_check-t;
      long room=S-(t&mask); if(chunk>room)chunk=room;
      long room_a=S-((t-a)&mask); if(chunk>room_a)chunk=room_a;
      long room_b=S-((t-b)&mask); if(chunk>room_b)chunk=room_b;
      int *dst=buf+(t&mask);
      int *src_a=buf+((t-a)&mask);
      int *src_b=buf+((t-b)&mask);
      for(long i=0;i<chunk;i++)dst[i]=(src_a[i]>>1)+(src_b[i]>>1);
      t+=chunk;
    }
    int all_le=1,all_ge=1;
    for(long i=t-b;i<t;i++){int v=buf[i&mask]; if(v>1)all_le=0; if(v<2)all_ge=0;}
    if(all_le)return 1;
    if(all_ge)return 0;
    next_check+=b;
  }
}
static int G_binary(int c,int d,int lo,int hi){
  if(lo<1)lo=1;
  while(lo>1&&!feas(c,d,lo)){hi=lo; lo=(int)(lo*0.9); if(lo<1)lo=1;}
  while(feas(c,d,hi)){lo=hi; hi=(int)(hi*1.1)+1;}
  while(lo+1<hi){int m=lo+(hi-lo)/2; if(feas(c,d,m))lo=m; else hi=m;}
  return lo;
}
static int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(void){
  int G1[240]={0},Gc1[161]={0};
  #pragma omp parallel for schedule(dynamic,1)
  for(int D=1;D<=239;D++){
    double s=2.0*D+1; double approx=0.044*s*s*s;
    G1[D]=G_binary(1,D,(int)(approx*0.9),(int)(approx*1.1)+2);
  }
  #pragma omp parallel for schedule(dynamic,1)
  for(int c=1;c<=160;c++){
    double s=c+2.0; double approx=0.044*s*s*s;
    Gc1[c]=G_binary(c,1,(int)(approx*0.8),(int)(approx*1.25)+2);
  }
  if(!(Gc1[2]==7&&G1[2]==7&&Gc1[3]==11&&Gc1[1]==3&&G1[3]==15)){
    fprintf(stderr,"example check failed\n"); return 1;
  }
  long long sum=0;
  for(int c=1;c<=160;c++)for(int d=1;d<=160;d++){
    if(gcd(c,d)!=1)continue;
    int cand=(d==1)?Gc1[c]:G1[d+(c-1)/2];
    int mult=160/(c>d?c:d);
    sum+=(long long)cand*mult;
  }
  long long correction=0;
  int mismatches=0;
  #pragma omp parallel for schedule(dynamic,16) reduction(+:correction,mismatches)
  for(int c=1;c<=160;c++){
    for(int d=2;d<=160;d++){
      if(gcd(c,d)!=1)continue;
      int cand=G1[d+(c-1)/2];
      int ok_lo=feas(c,d,cand);
      int ok_hi=feas(c,d,cand+1);
      if(!(ok_lo&&!ok_hi)){
        int trueG;
        if(ok_lo&&ok_hi)trueG=G_binary(c,d,cand+1,cand+2);
        else trueG=G_binary(c,d,1,cand);
        int mult=160/(c>d?c:d);
        correction+=(long long)(trueG-cand)*mult;
        mismatches++;
      }
    }
  }
  fprintf(stderr,"verified coprime pairs with d>1, mismatches=%d\n",mismatches);
  printf("%lld\n",sum+correction);
  return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "solve986.c")
        exe = os.path.join(td, "solve986")
        with open(src, "w") as f:
            f.write(_C)
        for extra in (["-fopenmp"], []):
            try:
                subprocess.run(
                    ["gcc", "-O3", "-march=native", *extra, "-o", exe, src, "-lm"],
                    check=True, capture_output=True, text=True)
                break
            except subprocess.CalledProcessError:
                continue
        else:
            raise RuntimeError("could not compile C helper")
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

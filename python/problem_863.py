"""Project Euler 863: Different Dice.
https://projecteuler.net/problem=863

Summary: sum of optimal expected roll counts for emulating k-sided dice, k<=1000.
Approach: with r leftover outcomes, rolling a d-sided die (d=5 or 6) stops
with probability 1-(dr mod k)/(dr) and otherwise continues from remainder
dr mod k.  Thus R(k) is the value of a Markov decision process on remainders
1..k-1 with Bellman equation F(r)=min_d 1+((dr mod k)/(dr))F(dr mod k).
Policy iteration evaluates a policy exactly on its functional graph (chains
into a cycle) and improves it until stable.  A C helper sums R(k) for
k=2..1000, reproducing S(30)=56.054622.
Answer: 3862.871397
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
double R_of_n(int n){
 if(n<=1)return 0;
 int *pol=malloc(n*sizeof(int));for(int i=0;i<n;i++)pol[i]=5;
 double *F=malloc(n*sizeof(double));
 int *state=malloc(n*sizeof(int));
 int *path=malloc(n*sizeof(int));
 int *pos=malloc(n*sizeof(int));
 for(int iter=0;iter<100;iter++){
   memset(state,0,n*sizeof(int));F[0]=0;state[0]=1;
   for(int start=1;start<n;start++){
     if(state[start])continue;
     int plen=0,r=start;
     for(int i=0;i<n;i++)pos[i]=-1;
     while(r!=0&&!state[r]&&pos[r]==-1){
       pos[r]=plen;path[plen++]=r;r=(pol[r]*r)%n;
     }
     if(r!=0&&pos[r]!=-1){
       int cs=pos[r];double A=0,B=1;
       for(int i=cs;i<plen;i++){
         int node=path[i],d=pol[node],s=(d*node)%n;
         double coef=s?(double)s/(d*node):0;
         A+=B;B*=coef;
       }
       F[path[cs]]=A/(1-B);state[path[cs]]=1;
       for(int i=plen-1;i>cs;i--){
         int node=path[i],d=pol[node],s=(d*node)%n;
         double coef=s?(double)s/(d*node):0;
         F[node]=1+coef*(s?F[s]:0);state[node]=1;
       }
       plen=cs;
     }
     for(int i=plen-1;i>=0;i--){
       int node=path[i],d=pol[node],s=(d*node)%n;
       double coef=s?(double)s/(d*node):0;
       F[node]=1+coef*(s?F[s]:0);state[node]=1;
     }
   }
   int changed=0;
   for(int r=1;r<n;r++){
     double best=1e100;int bestd=pol[r];
     for(int di=0;di<2;di++){
       int d=di?6:5,s=(d*r)%n;
       double coef=s?(double)s/(d*r):0;
       double val=1+coef*(s?F[s]:0);
       if(val<best-1e-12){best=val;bestd=d;}
     }
     if(bestd!=pol[r]){pol[r]=bestd;changed=1;}
   }
   if(!changed){
     double ans=F[1];
     free(pol);free(F);free(state);free(path);free(pos);
     return ans;
   }
 }
 return F[1];
}
int main(int argc,char**argv){
 int N=atoi(argv[1]);double s=0;
 for(int k=2;k<=N;k++)s+=R_of_n(k);
 printf("%.10f\n",s);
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
    assert run_c(["30"]).startswith("56.054622")
    ans = f"{float(run_c(['1000'])):.6f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

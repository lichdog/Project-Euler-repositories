"""Project Euler 871: Drifting Subsets.
https://projecteuler.net/problem=871

Summary: sum of maximum drifting-subset sizes for f_n(x)=x^3+x+1 mod n,
n=100001..100100.
Approach: A is drifting iff f is injective on A and A is disjoint from f(A).
In the functional graph this means: no vertex and its image are both chosen,
and at most one preimage of any vertex is chosen.  Tree parts feeding cycles
are handled by DP (chosen/not, with at most one chosen child), and each
directed cycle by a two-state ring DP that also accounts for the cycle
predecessor in the at-most-one-preimage rule.  A C helper evaluates all 100
values, reproducing D(f_5)=1 and D(f_10)=3.
Answer: 2848790
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int D_of_n(int n){
 int *f=malloc(n*sizeof(int));
 int *indeg=calloc(n,sizeof(int));
 for(int x=0;x<n;x++){
   long long v=(long long)x*x%n;v=v*x%n;v=(v+x+1)%n;
   f[x]=(int)v;indeg[v]++;
 }
 int *queue=malloc(n*sizeof(int));int qh=0,qt=0;
 for(int i=0;i<n;i++)if(indeg[i]==0)queue[qt++]=i;
 char *removed=calloc(n,1);
 int *order=malloc(n*sizeof(int));int olen=0;
 while(qh<qt){
   int v=queue[qh++];removed[v]=1;order[olen++]=v;
   int to=f[v];if(--indeg[to]==0)queue[qt++]=to;
 }
 int *dp0=calloc(n,sizeof(int)),*dp1=calloc(n,sizeof(int));
 int *sum0=calloc(n,sizeof(int)),*bestgain=calloc(n,sizeof(int));
 for(int i=0;i<olen;i++){
   int v=order[i];
   dp1[v]=1+sum0[v];
   dp0[v]=sum0[v]+(bestgain[v]>0?bestgain[v]:0);
   int to=f[v];
   sum0[to]+=dp0[v];
   int gain=dp1[v]-dp0[v];
   if(gain>bestgain[to])bestgain[to]=gain;
 }
 int total=0;
 char *seen=calloc(n,1);
 int *cyc=malloc(n*sizeof(int));
 for(int s=0;s<n;s++)if(!removed[s]&&!seen[s]){
   int k=0,v=s;
   while(!seen[v]){seen[v]=1;cyc[k++]=v;v=f[v];}
   int best=-1000000000;
   for(int first=0;first<2;first++){
     if(k==1&&first==1)continue;
     int curdp[2]={-1000000000,-1000000000};
     curdp[first]=0;
     for(int i=0;i<k;i++){
       int vtx=cyc[i];
       int A=1+sum0[vtx];
       int B=sum0[vtx]+(bestgain[vtx]>0?bestgain[vtx]:0);
       int C=sum0[vtx];
       int ndp[2]={-1000000000,-1000000000};
       if(i==0){
         ndp[first]=0; /* node 0 value added at the end */
       }else{
         for(int prev=0;prev<2;prev++)if(curdp[prev]>-100000000)
           for(int curr=0;curr<2;curr++){
             if(curr&&prev)continue;
             int val=curr?A:(prev?C:B);
             if(curdp[prev]+val>ndp[curr])ndp[curr]=curdp[prev]+val;
           }
       }
       curdp[0]=ndp[0];curdp[1]=ndp[1];
     }
     int v0=cyc[0];
     int A0=1+sum0[v0];
     int B0=sum0[v0]+(bestgain[v0]>0?bestgain[v0]:0);
     int C0=sum0[v0];
     for(int last=0;last<2;last++)if(curdp[last]>-100000000){
       if(first&&last)continue;
       int val=first?A0:(last?C0:B0);
       if(curdp[last]+val>best)best=curdp[last]+val;
     }
   }
   total+=best;
 }
 free(f);free(indeg);free(queue);free(removed);free(order);
 free(dp0);free(dp1);free(sum0);free(bestgain);free(seen);free(cyc);
 return total;
}
int main(int argc,char**argv){
 if(argc>2){printf("%d\n",D_of_n(atoi(argv[1])));return 0;}
 long long ans=0;
 for(int i=1;i<=100;i++)ans+=D_of_n(100000+i);
 printf("%lld\n",ans);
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
    assert run_c(["5", "x"]) == "1"
    assert run_c(["10", "x"]) == "3"
    ans = int(run_c([]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

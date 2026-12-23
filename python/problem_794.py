"""Seventeen points in successively refined intervals.

https://projecteuler.net/problem=794

Approach: at step n each of x_1..x_n lies in a distinct bin
[k/n, (k+1)/n).  A state is therefore described by, for each point,
the interval obtained by intersecting its bins at all steps so far;
the left endpoints give a lower bound for the final sum, and choosing
every point at its left endpoint realises the bin assignments, so the
optimum is the minimum, over all sequences of bin assignments, of the
sum of left endpoints after step 17.  An embedded C helper searches
these assignment sequences depth-first: at each step it enumerates
the perfect matchings between points and bins compatible with the
current intervals (exact rational interval endpoints, so overlap
tests are exact), tries them in order of increasing left-endpoint
sum, and prunes branches whose sum already reaches the incumbent.
The search visits under 70000 states.  The optimal left endpoints are
returned as fractions and summed exactly.

Answer: 8.146681749623
"""

import os
import subprocess
import tempfile
from decimal import Decimal, getcontext
from fractions import Fraction

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct{int ln,ld,un,ud; double l,u;} Interval;
typedef struct{double sum; unsigned char assign[17];} Cand;
int TARGET;
double best=1e100;
Interval beststate[17];
long long nodes=0;
int cmp_cand(const void*a,const void*b){double x=((Cand*)a)->sum,y=((Cand*)b)->sum;return (x>y)-(x<y);}
// matching generation globals per dfs call (recursion via function with context struct)
typedef struct{
 Interval ext[17]; int n; int opts[17][17]; int nopts[17]; int order[17];
 int used[17]; int assign[17]; Cand *cands; int ncand,cap;
} Gen;
void gen_rec(Gen*g,int t){
 if(t==g->n){
   if(g->ncand==g->cap){g->cap=g->cap?g->cap*2:64; g->cands=realloc(g->cands,g->cap*sizeof(Cand));}
   Cand*c=&g->cands[g->ncand++];
   c->sum=0;
   for(int i=0;i<g->n;i++){
     int k=g->assign[i]; c->assign[i]=k;
     double l=g->ext[i].l; double bl=(double)k/g->n; if(bl>l)l=bl;
     c->sum+=l;
   }
   return;
 }
 int i=g->order[t];
 for(int j=0;j<g->nopts[i];j++){
   int k=g->opts[i][j];
   if(!g->used[k]){g->used[k]=1;g->assign[i]=k;gen_rec(g,t+1);g->used[k]=0;}
 }
}
void dfs(Interval *intervals,int ncur,double suml){
 nodes++;
 if(suml>=best-1e-12) return;
 if(ncur==TARGET){
   best=suml; memcpy(beststate,intervals,sizeof(Interval)*ncur);
   return;
 }
 int n=ncur+1;
 Gen g; memset(&g,0,sizeof(g)); g.n=n;
 for(int i=0;i<ncur;i++)g.ext[i]=intervals[i];
 g.ext[ncur]=(Interval){0,1,1,1,0.0,1.0};
 for(int i=0;i<n;i++){
   int c=0;
   for(int k=0;k<n;k++){
     // l < (k+1)/n and k/n < u
     if(g.ext[i].ln*n < (k+1)*g.ext[i].ld && k*g.ext[i].ud < g.ext[i].un*n)
       g.opts[i][c++]=k;
   }
   g.nopts[i]=c; g.order[i]=i;
 }
 // sort order by nopts
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(g.nopts[g.order[j]]<g.nopts[g.order[i]]){int t=g.order[i];g.order[i]=g.order[j];g.order[j]=t;}
 gen_rec(&g,0);
 qsort(g.cands,g.ncand,sizeof(Cand),cmp_cand);
 for(int ci=0;ci<g.ncand;ci++){
   if(g.cands[ci].sum>=best-1e-12) continue;
   Interval newint[17]; int ok=1;
   for(int i=0;i<n;i++){
     int k=g.cands[ci].assign[i];
     Interval in=g.ext[i];
     // l=max(l,k/n)
     if(k*in.ld > in.ln*n){in.ln=k;in.ld=n;in.l=(double)k/n;}
     if((k+1)*in.ud < in.un*n){in.un=k+1;in.ud=n;in.u=(double)(k+1)/n;}
     if(in.ln*in.ud >= in.un*in.ld){ok=0;break;}
     newint[i]=in;
   }
   if(ok) dfs(newint,n,g.cands[ci].sum);
 }
 free(g.cands);
}
int main(int argc,char**argv){
 TARGET=atoi(argv[1]);
 Interval init[17];
 dfs(init,0,0);
 for(int i=0;i<TARGET;i++)printf("%d/%d ",beststate[i].ln,beststate[i].ld);
 printf("\n");
 return 0;
}

"""


def F(n: int) -> Fraction:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "points.c")
        exe = os.path.join(td, "points")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(n)], capture_output=True, text=True, check=True
        ).stdout.split()
    return sum(Fraction(token) for token in out)


def solve() -> str:
    getcontext().prec = 50
    value = F(17)
    text = f"{Decimal(value.numerator) / Decimal(value.denominator):.12f}"
    print(text)
    return text


if __name__ == "__main__":
    solve()

"""Project Euler 852: Coins in a Box.
https://projecteuler.net/problem=852

Summary: optimal expected score with 50 fair and 50 biased coins.
Approach: with f fair and u unfair coins left, the value splits into an
optimal-stopping value U(f/(f+u)) for the current coin plus the expected
value of the remaining box after its type is revealed.  U depends only on
the prior: posterior log-odds move by -log(3/2) on heads and +log(2) on
tails, stopping pays max(70p-50, 20-70p), and tossing costs 1.  Stopping is
certainly optimal outside log-odds +-4.3 (tossing can gain at most 19), so
the backward DP over (heads,tails) only needs a narrow band; depth 400 makes
the truncation error far below the printed precision.  A small C helper
evaluates U for every reduced ratio f/u and then the (f,u) recursion; it
reproduces S(1)=20.558591.
Answer: 130.313496
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
double U_ratio(int f,int u,int depth){
 double logodds0=log((double)f/u);
 double *Wnext=calloc(depth+3,sizeof(double));
 double *W=calloc(depth+3,sizeof(double));
 char *valid_next=calloc(depth+3,1),*valid=calloc(depth+3,1);
 for(int s=depth;s>=0;s--){
   double center=(logodds0+s*log(2.0))/log(3.0);
   int h_lo=(int)floor(center-4.3/log(3.0))-1; if(h_lo<0)h_lo=0;
   int h_hi=(int)ceil(center+4.3/log(3.0))+1; if(h_hi>s)h_hi=s;
   double odds=exp(logodds0+s*log(2.0)-h_lo*log(3.0));
   for(int h=h_lo;h<=h_hi;h++){
     double p=odds/(1+odds);
     double stop=(p>=0.5)?70*p-50:20-70*p;
     if(s==depth){W[h]=stop;}
     else{
       double u_heads,u_tails;
       if(valid_next[h+1])u_heads=Wnext[h+1];
       else{double oo=exp(logodds0+(s+1)*log(2.0)-(h+1)*log(3.0));
            double pp=oo/(1+oo);u_heads=(pp>=0.5)?70*pp-50:20-70*pp;}
       if(valid_next[h])u_tails=Wnext[h];
       else{double oo=exp(logodds0+(s+1)*log(2.0)-h*log(3.0));
            double pp=oo/(1+oo);u_tails=(pp>=0.5)?70*pp-50:20-70*pp;}
       double ph=0.75-0.25*p;
       double toss=-1+ph*u_heads+(1-ph)*u_tails;
       W[h]=stop>toss?stop:toss;
     }
     valid[h]=1; odds/=3.0;
   }
   double *tmp=Wnext;Wnext=W;W=tmp;
   char *ctmp=valid_next;valid_next=valid;valid=ctmp;
   for(int i=0;i<depth+3;i++)valid[i]=0;
   if(s==0){double ans=Wnext[0];free(Wnext);free(W);
             free(valid_next);free(valid);return ans;}
 }
 return 0;
}
int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
 int N=atoi(argv[1]);int depth=400;
 static double V[64][64]; static double cache[64][64];
 static char have[64][64];
 for(int total=0;total<=2*N;total++)
  for(int f=0;f<=N;f++){
   int u=total-f; if(u<0||u>N)continue;
   if(f==0||u==0){V[f][u]=20.0*total;continue;}
   int g=gcd(f,u),rf=f/g,ru=u/g;
   if(!have[rf][ru]){cache[rf][ru]=U_ratio(rf,ru,depth);have[rf][ru]=1;}
   double p=(double)f/total;
   V[f][u]=cache[rf][ru]+p*V[f-1][u]+(1-p)*V[f][u-1];
  }
 printf("%.10f\n",V[N][N]);
}
"""


def run_c(args):
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "sol.c"
        exe = Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src), "-lm"],
                       check=True)
        out = subprocess.run([str(exe), *args], check=True,
                             capture_output=True, text=True)
    return out.stdout.strip()


def solve():
    assert f"{float(run_c(['1'])):.6f}" == "20.558591"
    ans = f"{float(run_c(['50'])):.6f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

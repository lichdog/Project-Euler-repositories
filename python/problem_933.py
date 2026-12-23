"""Problem 933: Sum over rectangle sizes of the number of winning first paper cuts.
Approach: Grundy numbers G(w,h) stabilise in h for fixed w: writing a cut value through
d_{a,b}(t)=G(a,t)^G(b,t) for a+b=w, the move set is {d(y)^d(h-y)}, which is constant once
h>=2*max stabilisation threshold of smaller widths, so widths are built up in order in C.
Winning cuts are then counted pair by pair: for ordered a,b>=1 with a+b<=123 the contribution
is the number of positive y,z with y+z<=1234567 and d_{a,b}(y)=d_{a,b}(z), evaluated from the
finite transient of d and its constant tail.
Answer: 5707485980743099
Link: https://projecteuler.net/problem=933
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static short g[256][40005];
static int cval[256], Tval[256];
static int getg(int x,int y){ return y>=Tval[x]?cval[x]:g[x][y]; }
int main(int argc,char**argv){
 int W=atoi(argv[1]); long long H=atoll(argv[2]);
 g[1][1]=0; cval[1]=0; Tval[1]=1;
 int maxT=1;
 static int seen[8192]; int stamp=1;
 for(int w=2;w<=W;w++){
  int B=2*maxT+2;
  // pairs
  typedef struct {int x,z,Tmax,dinf; short *d; int *stab; int nstab;} Pair;
  Pair pairs[128]; int np=0;
  for(int x=1;x<=w/2;x++){
   int z=w-x;
   int Tmax=Tval[x]>Tval[z]?Tval[x]:Tval[z];
   Pair *pr=&pairs[np++];
   pr->x=x; pr->z=z; pr->Tmax=Tmax; pr->dinf=cval[x]^cval[z];
   pr->d=malloc((Tmax+1)*sizeof(short));
   for(int y=1;y<Tmax;y++) pr->d[y]=getg(x,y)^getg(z,y);
   // stabilized move values
   pr->stab=malloc((Tmax+1)*sizeof(int)); pr->nstab=0;
   ++stamp;
   // 0
   seen[0]=stamp; pr->stab[pr->nstab++]=0;
   for(int y=1;y<Tmax;y++){
    int v=pr->d[y]^pr->dinf;
    if(v<8192 && seen[v]!=stamp){seen[v]=stamp; pr->stab[pr->nstab++]=v;}
   }
  }
  for(int h=1;h<=B;h++){
   if(h<w){g[w][h]=getg(h,w); continue;}
   ++stamp;
   for(int pi=0;pi<np;pi++){
    Pair *pr=&pairs[pi];
    if(h>=2*pr->Tmax){
     for(int i=0;i<pr->nstab;i++) seen[pr->stab[i]]=stamp;
    }else{
     int ymax=h-1; if(ymax>pr->Tmax-1) ymax=pr->Tmax-1;
     for(int y=1;y<=ymax;y++){
      int dhy = (h-y>=pr->Tmax)?pr->dinf:pr->d[h-y];
      int v=pr->d[y]^dhy;
      if(v<8192) seen[v]=stamp;
     }
    }
   }
   int mex=0; while(mex<8192 && seen[mex]==stamp) mex++;
   g[w][h]=mex;
  }
  for(int pi=0;pi<np;pi++){free(pairs[pi].d); free(pairs[pi].stab);}
  cval[w]=g[w][B];
  int t=B; while(t>1 && g[w][t-1]==cval[w]) t--;
  Tval[w]=t;
  if(t>maxT) maxT=t;
 }
 // D(W,H) via ordered pairs a,b>=1,a+b<=W
 __int128 D=0;
 for(int a=1;a<=W;a++) for(int b=1;b<=W-a;b++){
  if(a>b) continue;
  int mult=(a==b?1:2);
  int Tmax=Tval[a]>Tval[b]?Tval[a]:Tval[b];
  int dinf=cval[a]^cval[b];
  // frequencies of d[t] for t<Tmax, t>=1; also positions where d=dinf
  static int freq[8192]; static int seenf[8192]; static int stampf=1;
  ++stampf;
  int vals[8192]; int nvals=0;
  long long s0=0; __int128 sum_small_pos=0;
  for(int t=1;t<Tmax;t++){
   int v=getg(a,t)^getg(b,t);
   if(v==dinf){s0++; sum_small_pos+=t;}
   if(seenf[v]!=stampf){seenf[v]=stampf; freq[v]=0; vals[nvals++]=v;}
   freq[v]++;
  }
  __int128 contrib=0;
  for(int i=0;i<nvals;i++){
   int v=vals[i];
   if(v!=dinf) contrib+=(__int128)freq[v]*freq[v];
  }
  // dinf value: small-small
  contrib+=(__int128)s0*s0;
  // small-large + large-small: z>=Tmax, y+z<=H
  // sum_{y in S} (H-y-Tmax+1), assuming positive
  __int128 small_large = (__int128)s0*(H-Tmax+1)-sum_small_pos;
  contrib += 2*small_large;
  // large-large
  long long M=H-2LL*Tmax;
  if(M>=0) contrib += (__int128)(M+1)*(M+2)/2;
  D += (__int128)mult*contrib;
 }
 char buf[64]; int pos=63; buf[pos]=0;
 if(D==0) buf[--pos]='0';
 while(D>0){buf[--pos]='0'+(int)(D%10); D/=10;}
 printf("%s\n",buf+pos);
 return 0;
}

"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, "123", "1234567"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

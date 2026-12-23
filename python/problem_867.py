"""Project Euler 867: Tiling Dodecagon.
https://projecteuler.net/problem=867

Summary: count tilings of a side-10 regular dodecagon by unit regular polygons.
Approach: only triangles, squares, hexagons and dodecagons can occur.
Refining hexagons into six triangles and dodecagons into a hexagon ringed by
squares and triangles gives a square-triangle skeleton.  Such skeletons are
exactly concentric layers: an equiangular dodecagon with alternating sides
p,q grows by a triangle-trapezoid/square-strip layer incrementing p or q, so
skeletons are words with n increments of each kind.  In a skeleton, hexagon
tiles correspond to independent sets of interior lattice points of the
triangular patches formed by each run of equal layers (a central hexagonal
patch for the first run, six trapezoid patches for later runs); a dodecagon
tile is possible only at the centre when the first run has length 1, with
weight 1/2 because it refines in two ways.  Patch independent sets are
counted by row-transfer DP with subset-sum transforms, and a DP over
(p,q,last layer,run length) sums over words.  This reproduces T(1)=5,
T(2)=48, T(3)=228912, and per-word brute-force cluster counts for n<=6
checked during development.
Answer: 870557257
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
const ll MOD=1000000007LL;
ll modpow(ll a,ll e){ll r=1;while(e){if(e&1)r=r*a%MOD;a=a*a%MOD;e>>=1;}return r;}
ll count_rows(int nrows,int *widths,int neigh[][32]){
 if(nrows==0)return 1;
 int wc=widths[0];
 ll *dp=calloc(1<<wc,sizeof(ll));
 for(int mask=0;mask<(1<<wc);mask++)if(!(mask&(mask<<1)))dp[mask]=1;
 for(int r=0;r+1<nrows;r++){
   int wn=widths[r+1];
   ll *F=malloc((1<<wc)*sizeof(ll));
   memcpy(F,dp,(1<<wc)*sizeof(ll));
   for(int bit=0;bit<wc;bit++)
     for(int mask=0;mask<(1<<wc);mask++)if(mask&(1<<bit)){
       F[mask]+=F[mask^(1<<bit)];if(F[mask]>=MOD)F[mask]-=MOD;
     }
   ll *ndp=calloc(1<<wn,sizeof(ll));
   int full=(1<<wc)-1;
   for(int mask=0;mask<(1<<wn);mask++){
     if(mask&(mask<<1))continue;
     int forbidden=0;
     for(int j=0;j<wn;j++)if(mask&(1<<j))forbidden|=neigh[r][j];
     ndp[mask]=F[full^forbidden];
   }
   free(dp);free(F);dp=ndp;wc=wn;
 }
 ll ans=0;
 for(int mask=0;mask<(1<<wc);mask++){ans+=dp[mask];if(ans>=MOD)ans-=MOD;}
 free(dp);return ans;
}
ll H_hex(int a){
 int nrows=2*a-1,widths[32],umin[32],neigh[32][32]={0};
 for(int idx=0;idx<nrows;idx++){
   int v=idx-(a-1);
   int lo=-(a-1);if(-(a-1)-v>lo)lo=-(a-1)-v;
   int hi=a-1;if((a-1)-v<hi)hi=(a-1)-v;
   umin[idx]=lo;widths[idx]=hi-lo+1;
 }
 for(int r=0;r+1<nrows;r++)
   for(int j=0;j<widths[r+1];j++){
     int up=umin[r+1]+j,mask=0;
     for(int i=0;i<widths[r];i++){
       int u=umin[r]+i;
       if(up-u==0||up-u==-1)mask|=1<<i;
     }
     neigh[r][j]=mask;
   }
 return count_rows(nrows,widths,neigh);
}
ll H_trap(int s0,int L){
 if(L<=1)return 1;
 int nrows=L-1,widths[32],neigh[32][32]={0};
 for(int idx=0;idx<nrows;idx++){
   int w=s0+idx; /* j=idx+1, width s0+j-1 */
   widths[idx]=w<0?0:w;
 }
 for(int r=0;r+1<nrows;r++){
   int j=r+1;
   for(int jp=0;jp<widths[r+1];jp++){
     int x2p=-(j+1)+2+2*jp,mask=0;
     for(int i=0;i<widths[r];i++){
       int x2=-j+2+2*i;
       if(abs(x2p-x2)==1)mask|=1<<i;
     }
     neigh[r][jp]=mask;
   }
 }
 return count_rows(nrows,widths,neigh);
}
int main(int argc,char**argv){
 int n=atoi(argv[1]);
 ll hex[16],trap[16][16];
 for(int a=1;a<=n;a++)hex[a]=H_hex(a);
 for(int s0=0;s0<=n;s0++)
   for(int L=1;L<=n;L++)trap[s0][L]=H_trap(s0,L);
 static ll dp[16][16][2][16][2];
 if(n>=1){dp[1][0][0][1][1]=1;dp[0][1][1][1][1]=1;}
 for(int p=0;p<=n;p++)for(int q=0;q<=n;q++)
  for(int last=0;last<2;last++)for(int run=1;run<=n;run++)
   for(int first=0;first<2;first++){
     ll val=dp[p][q][last][run][first];if(!val)continue;
     if(p==n&&q==n)continue;
     for(int nl=0;nl<2;nl++){
       int np=p+(nl==0),nq=q+(nl==1);
       if(np>n||nq>n)continue;
       if(nl==last){
         dp[np][nq][nl][run+1][first]=
           (dp[np][nq][nl][run+1][first]+val)%MOD;
       }else{
         ll factor;
         if(first)
           factor=(run==1)?(5*modpow(2,MOD-2)%MOD):hex[run];
         else{
           int s0=(last==0)?(p-run):(q-run);
           factor=modpow(trap[s0][run],6);
         }
         dp[np][nq][nl][1][0]=(dp[np][nq][nl][1][0]+val*factor)%MOD;
       }
     }
   }
 ll ans=0;
 for(int last=0;last<2;last++)for(int run=1;run<=n;run++)
  for(int first=0;first<2;first++){
    ll val=dp[n][n][last][run][first];if(!val)continue;
    ll factor;
    if(first)factor=(run==1)?(5*modpow(2,MOD-2)%MOD):hex[run];
    else factor=modpow(trap[n-run][run],6);
    ans=(ans+val*factor)%MOD;
  }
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
    assert run_c(["1"]) == "5"
    assert run_c(["2"]) == "48"
    assert run_c(["3"]) == "228912"
    ans = int(run_c(["10"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

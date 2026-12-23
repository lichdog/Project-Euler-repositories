"""Problem 923: Count ordered tuples of staircases won by Right in the one-step move game.
Approach: For a staircase, let alpha (resp. beta) be the final score
(Right moves minus Down moves, with passes allowed) when Right (resp. Down)
moves first in that component; these are computed by DP over the remaining
right/down distances.  In a sum of components, optimal play is the alternating
draft on the values delta = alpha-beta: the total score is the sum of the beta
values plus the deltas at odd ranks when sorted decreasingly (verified against
brute-force play for small parameters and both given examples).  Counting
ordered 8-tuples by this score is done by DP over delta groups in an embedded
C helper.
Answer: 740759929
Link: https://projecteuler.net/problem=923
"""
import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const int MOD=1000000007;
static long long comb_small[32][32];
int main(int argc,char**argv){
 int m=atoi(argv[1]); int W=atoi(argv[2]);
 for(int i=0;i<32;i++){comb_small[i][0]=comb_small[i][i]=1;for(int j=1;j<i;j++){comb_small[i][j]=comb_small[i-1][j-1]+comb_small[i-1][j];}}
 // dist[delta][beta+W]
 int Dmax=W+2;
 long long *dist=calloc((Dmax+1)*(2*W+1),sizeof(long long));
 for(int a=1;a<W;a++) for(int b=1;b<W-a;b++){
   int kmax=W-a-b;
   int pmax=b*kmax-1,qmax=a*kmax-1;
   int stride=qmax+1;
   short *VR=malloc((pmax+1)*stride*sizeof(short));
   short *VD=malloc((pmax+1)*stride*sizeof(short));
   for(int p=0;p<=pmax;p++) for(int q=0;q<=qmax;q++){
       int vr,vd;
       if(p==0&&q==0){vr=vd=0;}
       else if(p==0){vr=vd=-q;}
       else if(q==0){vr=vd=p;}
       else{
         int qr=(p%b==0)?q-a:q; if(qr<0)qr=0;
         vr=1+VD[(p-1)*stride+qr];
         int pd=(q%a==0)?p-b:p; if(pd<0)pd=0;
         vd=-1+VR[pd*stride+(q-1)];
       }
       VR[p*stride+q]=vr; VD[p*stride+q]=vd;
   }
   for(int k=1;k<=kmax;k++){
     int p=b*k-1,q=a*k-1;
     int alpha=VR[p*stride+q],beta=VD[p*stride+q];
     int delta=alpha-beta;
     dist[delta*(2*W+1)+(beta+W)]++;
   }
   free(VR);free(VD);
 }
 int Smin=-m*W-5, Smax=m*W+m*W+5;
 int Ssize=Smax-Smin+1;
 int *dp=calloc((m+1)*Ssize,sizeof(int));
 int *ndp=calloc((m+1)*Ssize,sizeof(int));
 dp[0*Ssize+(0-Smin)]=1;
 // power[c][beta_sum + m*W]
 int Bsize=2*m*W+1;
 int *power=calloc((m+1)*Bsize,sizeof(int));
 for(int d=Dmax;d>=0;d--){
   // check group nonempty
   long long tot=0; for(int beta=-W;beta<=W;beta++)tot+=dist[d*(2*W+1)+(beta+W)];
   if(!tot)continue;
   memset(power,0,(m+1)*Bsize*sizeof(int));
   power[0*Bsize+(0+m*W)]=1;
   for(int c=0;c<m;c++){
     for(int bs=-c*W;bs<=c*W;bs++){
       int val=power[c*Bsize+(bs+m*W)]; if(!val)continue;
       for(int beta=-W;beta<=W;beta++){
         long long cnt=dist[d*(2*W+1)+(beta+W)]; if(!cnt)continue;
         int *dest=&power[(c+1)*Bsize+(bs+beta+m*W)];
         *dest=(*dest+(long long)val*(cnt%MOD))%MOD;
       }
     }
   }
   memcpy(ndp,dp,(m+1)*Ssize*sizeof(int));
   for(int n=0;n<=m;n++){
     for(int c=1;c<=m-n;c++){
       int odd_ranks=0;
       for(int rank=n+1;rank<=n+c;rank++) if(rank%2==1)odd_ranks++;
       int contrib=d*odd_ranks;
       long long comb=comb_small[n+c][c]%MOD;
       for(int S=Smin;S<=Smax;S++){
         int val=dp[n*Ssize+(S-Smin)]; if(!val)continue;
         for(int bs=-c*W;bs<=c*W;bs++){
           int pw=power[c*Bsize+(bs+m*W)]; if(!pw)continue;
           int ns=S+bs+contrib;
           int *dest=&ndp[(n+c)*Ssize+(ns-Smin)];
           *dest=(*dest+(long long)val*pw%MOD*comb)%MOD;
         }
       }
     }
   }
   memcpy(dp,ndp,(m+1)*Ssize*sizeof(int));
 }
 long long ans=0;
 for(int S=1;S<=Smax;S++)ans+=dp[m*Ssize+(S-Smin)];
 printf("%lld\n",ans%MOD);
 return 0;
}

"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "young_b.c")
        exe = os.path.join(tmp, "young_b")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, "8", "64"], check=True, capture_output=True, text=True
        )
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

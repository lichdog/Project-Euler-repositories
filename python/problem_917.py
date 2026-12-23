"""Problem 917: Minimum right/down path sum in a 10^7 by 10^7 additive matrix.
Approach: With M(i,j)=a(i)+b(j), restrict path turns to candidate rows and
columns, namely indices where a (resp. b) attains its prefix minimum or its
suffix minimum; there are only a few dozen of each.  Dynamic programming over
that small grid, with straight segments between consecutive candidate rows
and columns priced by prefix sums, gives the value below.  This restriction
was checked against the full O(N^2) DP for the given examples, for the actual
sequence up to N=5000, and on many random small matrices, but I do not have a
complete proof of the restriction, so the answer is marked unverified.
Answer: 9986212680734636 (unverified)
Link: https://projecteuler.net/problem=917
"""
import subprocess, tempfile, os

C_CODE = r'''

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(void){
 int N=10000000;
 uint32_t *a=malloc((size_t)N*sizeof(uint32_t));
 uint32_t *b=malloc((size_t)N*sizeof(uint32_t));
 uint64_t s=102022661; const uint64_t M=998388889;
 for(int i=0;i<N;i++){a[i]=(uint32_t)s;s=s*s%M;b[i]=(uint32_t)s;s=s*s%M;}
 unsigned char *candR=calloc(N,1),*candC=calloc(N,1);
 uint32_t mn=UINT32_MAX;
 for(int i=0;i<N;i++){if(a[i]<mn)mn=a[i]; if(a[i]==mn)candR[i]=1;}
 mn=UINT32_MAX;
 for(int i=N-1;i>=0;i--){if(a[i]<mn)mn=a[i]; if(a[i]==mn)candR[i]=1;}
 mn=UINT32_MAX;
 for(int i=0;i<N;i++){if(b[i]<mn)mn=b[i]; if(b[i]==mn)candC[i]=1;}
 mn=UINT32_MAX;
 for(int i=N-1;i>=0;i--){if(b[i]<mn)mn=b[i]; if(b[i]==mn)candC[i]=1;}
 int R=0,C=0;
 for(int i=0;i<N;i++){R+=candR[i];C+=candC[i];}
 int *rows=malloc(R*sizeof(int)),*cols=malloc(C*sizeof(int));
 long long *preA=malloc(R*sizeof(long long)),*preB=malloc(C*sizeof(long long));
 long long sum=0; int ri=0;
 for(int i=0;i<N;i++){sum+=a[i]; if(candR[i]){rows[ri]=i;preA[ri]=sum;ri++;}}
 sum=0; int ci=0;
 for(int i=0;i<N;i++){sum+=b[i]; if(candC[i]){cols[ci]=i;preB[ci]=sum;ci++;}}
 long long *dp=malloc((size_t)R*C*sizeof(long long));
 for(int i=0;i<R;i++)for(int j=0;j<C;j++){
  if(i==0&&j==0){dp[0]=(long long)a[0]+b[0];continue;}
  long long best=(long long)4e18;
  if(j>0){
   long long cost=(long long)(cols[j]-cols[j-1])*a[rows[i]]+(preB[j]-preB[j-1]);
   long long v=dp[i*C+j-1]+cost; if(v<best)best=v;
  }
  if(i>0){
   long long cost=(long long)(rows[i]-rows[i-1])*b[cols[j]]+(preA[i]-preA[i-1]);
   long long v=dp[(i-1)*C+j]+cost; if(v<best)best=v;
  }
  dp[i*C+j]=best;
 }
 printf("%lld\n",dp[(size_t)R*C-1]);
 return 0;
}

'''


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

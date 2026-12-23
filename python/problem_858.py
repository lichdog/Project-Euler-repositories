"""Project Euler 858: LCM.
https://projecteuler.net/problem=858

Summary: sum of lcms of all subsets of {1..800} modulo 1e9+7.
Approach: split each integer into its 23-smooth part and at most one prime
factor above 23 (two such primes, or a square, would exceed 800).  The
smooth part of a subset lcm is determined by the exponent profile for
primes up to 23 (340200 profiles); a large prime contributes its factor
once if any selected number contains it.  Grouping numbers by large prime,
a group transition is DP + p*(nonempty-subset DP - DP), where subset
transitions take componentwise maxima of exponent profiles.  A C helper
runs this DP; it reproduces G(5)=528 and G(20) modulo 1e9+7.
Answer: 973077199
"""

import subprocess
import tempfile
from pathlib import Path

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
const int MOD=1000000007;
typedef struct{int large;unsigned char e[9];} Item;
int cmp_item(const void*a,const void*b){
 int la=((Item*)a)->large,lb=((Item*)b)->large;
 return (la>lb)-(la<lb);
}
int main(int argc,char**argv){
 int N=atoi(argv[1]);
 int small[]={2,3,5,7,11,13,17,19,23};
 int dims[9],strides[9],P=1;
 for(int i=0;i<9;i++){
   int e=0;long long pw=1;
   while(pw*small[i]<=N){pw*=small[i];e++;}
   dims[i]=e+1;strides[i]=P;P*=dims[i];
 }
 unsigned char *exps=malloc((size_t)P*9);
 for(int idx=0;idx<P;idx++){
   int x=idx;
   for(int i=0;i<9;i++){exps[(size_t)idx*9+i]=x%dims[i];x/=dims[i];}
 }
 Item *items=malloc(N*sizeof(Item));
 for(int n=1;n<=N;n++){
   int x=n;Item it;it.large=0;memset(it.e,0,9);
   for(int i=0;i<9;i++)while(x%small[i]==0){x/=small[i];it.e[i]++;}
   if(x>1)it.large=x;
   items[n-1]=it;
 }
 qsort(items,N,sizeof(Item),cmp_item);
 int *dp=calloc(P,sizeof(int));dp[0]=1;
 int *cur=malloc(P*sizeof(int));
 int i=0;
 while(i<N){
   int j=i;while(j<N&&items[j].large==items[i].large)j++;
   memcpy(cur,dp,P*sizeof(int));
   for(int k=i;k<j;k++){
     unsigned char *e=items[k].e;
     /* Descending index order is safe: targets are >= sources. */
     for(int idx=P-1;idx>=0;idx--){
       int val=cur[idx];if(!val)continue;
       unsigned char *ex=&exps[(size_t)idx*9];
       int target=0;
       for(int d=0;d<9;d++){
         int ee=ex[d]>e[d]?ex[d]:e[d];
         target+=ee*strides[d];
       }
       int nv=cur[target]+val;if(nv>=MOD)nv-=MOD;cur[target]=nv;
     }
   }
   long long factor=items[i].large?items[i].large:1;
   for(int idx=0;idx<P;idx++){
     long long diff=cur[idx]-dp[idx];if(diff<0)diff+=MOD;
     dp[idx]=(dp[idx]+factor*diff)%MOD;
   }
   i=j;
 }
 long long ans=0;
 for(int idx=0;idx<P;idx++)if(dp[idx]){
   long long lcm=1;
   for(int d=0;d<9;d++)
     for(int e=0;e<exps[(size_t)idx*9+d];e++)lcm=lcm*small[d]%MOD;
   ans=(ans+lcm*dp[idx])%MOD;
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
    assert run_c(["5"]) == "528"
    assert run_c(["20"]) == str(8463108648960 % 1_000_000_007)
    ans = int(run_c(["800"]))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

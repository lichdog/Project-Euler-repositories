"""Sum of minimum jumping-flea times over upward triangles in a hexagon.

https://projecteuler.net/problem=702

Write an upward triangle in the upper half in barycentric form
(alpha, beta, gamma) with alpha+beta+gamma = 2N-1 and beta < N.
After t jumps the flea can reach exactly the points whose coordinates
are A/2^t, B/2^t, C/2^t (scaled) with A+B+C = 0, |A|,|B|,|C| < 2^t
and A, B, C not all even; landing in the triangle is then equivalent
to a fractional-part condition.  With m = 2^t, J(T) > t iff
sum floor(m*alpha/N) over the three coordinates is at least 2m-2, so
S(N) is the sum over t of the number of triangles satisfying this.
For m < N that count simplifies to
    total - (m-1)(m-2) + inv(m),
where inv(m) is the inversion count of k -> (N mod m) k mod m,
computed by merge sort.  For N < m < 2N, writing r = m-N, the count
is the number of triangles attaining the maximal floor sum for r;
expanding that condition over residues modulo r reduces it to two
two-dimensional dominance counts, evaluated offline with a Fenwick
tree.  For 2N < m < 3N the count is zero.  A C helper implements
these counts; N = 123456789 needs t up to 27.

Answer: 622305608172525546
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll; typedef __int128 i128;
ll egcd(ll a,ll b,ll*x,ll*y){if(b==0){*x=1;*y=0;return a;}ll x1,y1;ll g=egcd(b,a%b,&x1,&y1);*x=y1;*y=x1-y1*(a/b);return g;}
ll modinv(ll a,ll mod){ll x,y;egcd(a,mod,&x,&y);x%=mod;if(x<0)x+=mod;return x;}
// inversion count of y_k=(v*k)%m, m power of two
ll inversion_count(ll m,ll v,unsigned int *a,unsigned int *b){
 if(m<=1)return 0;
 unsigned int mask=(unsigned int)(m-1); unsigned int y=0;
 for(ll k=0;k<m;k++){a[k]=y; y=(y+(unsigned int)v)&mask;}
 ll inv=0;
 for(ll width=1;width<m;width*=2){
   for(ll lo=0;lo<m;lo+=2*width){
     ll mid=lo+width; if(mid>m)mid=m;
     ll hi=lo+2*width; if(hi>m)hi=m;
     ll i=lo,j=mid,k=lo;
     while(i<mid && j<hi){
       if(a[i]<=a[j]) b[k++]=a[i++];
       else {b[k++]=a[j++]; inv+=mid-i;}
     }
     while(i<mid)b[k++]=a[i++];
     while(j<hi)b[k++]=a[j++];
   }
   memcpy(a,b,m*sizeof(unsigned int));
 }
 return inv;
}
ll count_max(ll N,ll r){
 ll L=N-r;
 ll Q=L/r; ll Rr=L%r;
 // A bounds
 ll bounds[2]={r+Rr,Rr};
 ll A[2]={0,0};
 if(r==1){
   A[0]=1;A[1]=1;
 }else{
   ll invN=modinv(N%r,r);
   ll step=(r-invN)%r;
   int *q=malloc(r*sizeof(int));
   ll cur=0; for(ll s=0;s<r;s++){q[s]=(int)cur; cur+=step; if(cur>=r)cur-=r;}
   // count queries per T
   int *cntT=calloc(r,sizeof(int));
   ll totalq=0;
   for(int type=0;type<2;type++){
     for(ll s=0;s<r;s++){
       ll T=bounds[type]-s; if(T>=r)T=r-1; if(T<0)continue;
       cntT[T]++; totalq++;
     }
   }
   int *offset=malloc((r+1)*sizeof(int)); offset[0]=0;
   for(ll i=0;i<r;i++)offset[i+1]=offset[i]+cntT[i];
   int *fill=malloc(r*sizeof(int)); memcpy(fill,offset,r*sizeof(int));
   int *queriesQ=malloc(totalq*sizeof(int)); unsigned char *queriesType=malloc(totalq);
   for(int type=0;type<2;type++){
     for(ll s=0;s<r;s++){
       ll T=bounds[type]-s; if(T>=r)T=r-1; if(T<0)continue;
       int pos=fill[T]++; queriesQ[pos]=(int)(r-1-q[s]); queriesType[pos]=type;
     }
   }
   int *bit=calloc(r+2,sizeof(int));
   for(ll t=0;t<r;t++){
     int idx=q[t]+1; while(idx<=r){bit[idx]++; idx+=idx&-idx;}
     for(int pos=offset[t];pos<offset[t+1];pos++){
       int qi=queriesQ[pos]+1; ll sum=0; while(qi>0){sum+=bit[qi]; qi-=qi&-qi;}
       A[queriesType[pos]]+=sum;
     }
   }
   free(q);free(cntT);free(offset);free(fill);free(queriesQ);free(queriesType);free(bit);
 }
 i128 total_q=(i128)r*(r+1)/2;
 i128 w0=(i128)(Q+1)*(Q+2)/2;
 i128 w1=(Q>=1)?(i128)Q*(Q+1)/2:0;
 i128 w2=(Q>=2)?(i128)(Q-1)*Q/2:0;
 i128 H;
 if(Q>=2) H=w2*total_q+(w1-w2)*A[0]+(w0-w1)*A[1];
 else if(Q==1) H=w1*A[0]+(w0-w1)*A[1]; // w2=0 but A0 bound? d<=r+Rr gives K>=0? check general small cases may not occur
 else H=w0*A[1];
 i128 count=(i128)(L+1)*(L+2)/2+H;
 return (ll)count;
}
int main(int argc,char**argv){
 ll N=atoll(argv[1]);
 i128 total128=(i128)(3*(i128)N*N+N)/2; ll Total=(ll)total128;
 ll maxm=1; while(maxm<N)maxm*=2; maxm/=2;
 unsigned int *a=malloc(maxm*sizeof(unsigned int)); unsigned int *b=malloc(maxm*sizeof(unsigned int));
 i128 sum=0;
 for(int t=0;;t++){
   ll m=1LL<<t; if(m>=3*N)break;
   ll count;
   if(m<N){
     ll inv=inversion_count(m,N%m,a,b);
     count=Total-(m-1)*(m-2)+inv;
   }else if(m<2*N){
     count=count_max(N,m-N);
   }else count=0;
   sum+=count;
 }
 char buf[64];int i=0; if(sum==0)puts("0"); else {while(sum>0){buf[i++]='0'+sum%10;sum/=10;} while(i--)putchar(buf[i]); putchar('\n');}
 return 0;
}
"""


def _run(args):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O3", "-o", exe, src, "-lm"],
                       check=True)
        env = dict(os.environ)

        out = subprocess.run([exe] + [str(a) for a in args],
                             capture_output=True, text=True, check=True, env=env)
    return out.stdout.strip()


def solve():
    assert int(_run([123])) == 167178
    assert int(_run([12345])) == 3185041956
    return int(_run([123456789]))


if __name__ == "__main__":
    print(solve())

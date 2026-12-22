"""Problem 433: Sum of Euclid's algorithm step counts over all pairs up to 5*10^6.
https://projecteuler.net/problem=433
Approach: Counting incidences between starting pairs and intermediate Euclid states, and reversing the steps, reduces the sum to counting quadruples a <= c <= 2a, A,C >= 1 with Aa + Cc <= N and gcd(a,c) = 1.  Split at a = K: small a are enumerated directly with a floor-sum lattice count; large a are handled by Mobius inversion over gcd(a,c), grouping equal values of (N/d, K/d) and counting lattice points in triangles, plus a short tail evaluated by brute force.  The tight loops are compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static inline int64_t floor_sum32(int32_t n,int32_t m,int32_t a,int32_t b){
 int64_t ans=0;
 while(1){
  if(a>=m){ans+=(int64_t)(n-1)*n/2*(a/m);a%=m;}
  if(b>=m){ans+=(int64_t)n*(b/m);b%=m;}
  int64_t y=(int64_t)a*n+b;
  if(y<m)break;
  n=(int32_t)(y/m);b=(int32_t)(y%m);
  int32_t tmp=m;m=a;a=tmp;
 }
 return ans;
}
static inline int igcd(int a,int b){while(b){int r=a%b;a=b;b=r;}return a;}

static int64_t tri_count(int A,int C,int M,int amin){
 int amax=M/(A+C);
 if(amax<amin)return 0;
 int a1=M/(A+2*C); if(a1>amax)a1=amax;
 int64_t total=0;
 if(a1>=amin){
  int64_t n=a1-amin+1;
  total+=n*(amin+a1)/2+n; // sum(a+1)
 }
 int l=a1+1; if(l<amin)l=amin;
 if(l<=amax){
  int n=amax-l+1;
  int64_t fs=floor_sum32(n,C,A,M-A*amax);
  total+=fs-(int64_t)(l+amax)*n/2+n;
 }
 return total;
}
static int64_t H_brute(int q){
 int64_t total=0;
 for(int a=1;a<=q;a++)for(int c=a;c<=2*a;c++){
  int Amax=(q-c)/a;
  if(Amax<=0)continue;
  total+=floor_sum32(Amax,c,a,q-Amax*a);
 }
 return total;
}
static int64_t count_C(int N,int K){
 // mu sieve up to max(K,N/2)
 int LIM=K>N/2?K:N/2;
 int *mu=malloc(sizeof(int)*(LIM+1));
 int *primes=malloc(sizeof(int)*(LIM+1));
 unsigned char *is_composite=calloc(LIM+1,1);
 int pcnt=0;mu[1]=1;
 for(int i=2;i<=LIM;i++){
  if(!is_composite[i]){primes[pcnt++]=i;mu[i]=-1;}
  for(int j=0;j<pcnt;j++){
   long long v=1LL*i*primes[j]; if(v>LIM)break;
   is_composite[v]=1;
   if(i%primes[j]==0){mu[v]=0;break;}
   mu[v]=-mu[i];
  }
 }
 int *mertens=malloc(sizeof(int)*(LIM+1));mertens[0]=0;
 for(int i=1;i<=LIM;i++)mertens[i]=mertens[i-1]+mu[i];
 // small a
 int64_t small=0;
 #pragma omp parallel for schedule(dynamic,64) reduction(+:small)
 for(int a=1;a<=K;a++){
  for(int t=0;t<=a;t++){
   if(igcd(a,t)!=1)continue;
   if(t==0){small+=(int64_t)N*(N-1)/2;continue;}
   int B1=N/(a+t);
   int64_t g=(int64_t)B1*(B1-1)/2;
   int Bmax=(N-t)/a;
   if(Bmax>B1)g+=floor_sum32(Bmax-B1,t,a,N-a*Bmax);
   small+=g;
  }
 }
 // large d<=K
 int Lmax=(N-1)/K;
 // group d by (N/d,K/d), coefficient = sum mu(d) over group
 typedef struct{int M;int amin;int coeff;} Group;
 Group *groups=malloc(sizeof(Group)*100000);int ngroups=0;
 for(int d=1;d<=(K<N?K:N);){
  int q1=N/d,q2=K/d;
  int dmax=N/q1;
  int dmax2=q2?K/q2:K;
  if(dmax2<dmax)dmax=dmax2;
  int coeff=mertens[dmax]-mertens[d-1];
  if(coeff){groups[ngroups].M=q1;groups[ngroups].amin=q2+1;groups[ngroups].coeff=coeff;ngroups++;}
  d=dmax+1;
 }
 int64_t large=0;
 #pragma omp parallel for schedule(dynamic,4) reduction(+:large)
 for(int gi=0;gi<ngroups;gi++){
  int M=groups[gi].M,amin=groups[gi].amin;
  int64_t sub=0;
  for(int A=1;A<Lmax;A++){
   for(int C=1;C<=Lmax-A;C++){
    sub+=tri_count(A,C,M,amin);
   }
  }
  large+=(int64_t)groups[gi].coeff*sub;
 }
 free(groups);
 // large d>K via H(q)
 int qmax=N/(K+1);
 int64_t *H=malloc(sizeof(int64_t)*(qmax+1));
 for(int q=0;q<=qmax;q++)H[q]=H_brute(q);
 int64_t tail=0;
 for(int d=K+1;d<=N/2;){
  int q=N/d;
  if(q<2)break;
  int dmax=N/q; if(dmax>N/2)dmax=N/2;
  int coeff=mertens[dmax]-mertens[d-1];
  tail+=(int64_t)coeff*H[q];
  d=dmax+1;
 }
 free(mu);free(primes);free(is_composite);free(mertens);free(H);
 return small+large+tail;
}
int64_t pe433_solve(int64_t N64,int64_t K64){
 int N=(int)N64; int K=(int)K64;
 int64_t C=count_C(N,K);
 int64_t F10=(int64_t)N*(N-1)/2;
 int64_t F11=(N%2==0)?(int64_t)(N/2-1)*(N/2):(int64_t)((N-1)/2)*((N-1)/2);
 return 4*C-2*F10-2*F11+(int64_t)N*(N+1)/2;
}
"""


def _load_library():
    tmp = tempfile.mkdtemp(prefix="pe433_")
    source = Path(tmp) / "pe433.c"
    library = Path(tmp) / "pe433.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-fopenmp", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.pe433_solve.argtypes = [ctypes.c_int64, ctypes.c_int64]
    lib.pe433_solve.restype = ctypes.c_int64
    return lib


def solve(n=5_000_000):
    lib = _load_library()
    return lib.pe433_solve(n, 20_000)


if __name__ == "__main__":
    print(solve())

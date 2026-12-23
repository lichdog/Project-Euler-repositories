"""Problem 947: Sum up to 10^6 of squared Fibonacci-sequence periods modulo m, modulo 999999893.
Approach: The period of (a,b) modulo m is its orbit size under the Fibonacci matrix.  For a
prime power q, fixed-point counts of F^d-I (from the Smith normal form, via p-adic valuations
of its entries and determinant) for d dividing the Pisano period of q give, by Moebius
inversion over the divisor lattice, the exact period histogram modulo q.  Histograms for
prime powers up to 5*10^5 are precomputed in C and combined over the prime-power factorisation
of each m by lcm convolution (Chinese remainder theorem); large primes are handled singly.
Answer: 213731313
Link: https://projecteuler.net/problem=947
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
typedef __int128 i128;
const ll MOD=999999893LL;
static int *spf;
static ll mulmod(ll a,ll b,ll mod){ return (ll)((i128)a*b%mod); }
static ll powmod(ll a,ll e,ll mod){ ll r=1%mod; while(e){ if(e&1)r=mulmod(r,a,mod); a=mulmod(a,a,mod); e>>=1;} return r;}
static void fib_pair(ll n,ll mod,ll *fn,ll *fn1){
 if(n==0){*fn=0;*fn1=1%mod;return;}
 ll a,b; fib_pair(n>>1,mod,&a,&b);
 ll t=(2*b%mod-a+mod)%mod;
 ll c=mulmod(a,t,mod);
 ll d=(mulmod(a,a,mod)+mulmod(b,b,mod))%mod;
 if(n&1){*fn=d;*fn1=(c+d)%mod;}else{*fn=c;*fn1=d;}
}
static int is_identity(ll d,ll q){ ll fd,fd1; fib_pair(d,q,&fd,&fd1); return fd==0 && fd1==1%q; }
static int pisano_prime(int p){
 if(p==2) return 3;
 if(p==5) return 20;
 ll leg=powmod(5,(p-1)/2,p);
 int cand=(leg==1)?p-1:2*(p+1);
 int x=cand;
 while(x>1){
  int r=spf[x];
  while(x%r==0)x/=r;
  while(cand%r==0 && is_identity(cand/r,p)) cand/=r;
 }
 return cand;
}
static int pisano_pp(int p,int k){
 int pi=pisano_prime(p); ll q=p;
 for(int e=2;e<=k;e++){q*=p; if(!is_identity(pi,q)) pi*=p;}
 return pi;
}
static int cmpint(const void*a,const void*b){int x=*(int*)a,y=*(int*)b;return (x>y)-(x<y);}
static int gen_divisors(int n,int *out){
 int facp[16],face[16],nf=0,x=n;
 while(x>1){int p=spf[x],c=0;while(x%p==0){x/=p;c++;}facp[nf]=p;face[nf]=c;nf++;}
 int cnt=1; out[0]=1;
 for(int i=0;i<nf;i++){
  int cur=cnt; ll pw=1;
  for(int e=1;e<=face[i];e++){pw*=facp[i]; for(int j=0;j<cur;j++) out[cnt++]=out[j]*(int)pw;}
 }
 qsort(out,cnt,sizeof(int),cmpint);
 return cnt;
}
static int vp_ll(ll n,int p){int c=0;while(n%p==0){n/=p;c++;}return c;}
static ll N_pp(int p,int k,int d){
 ll q=1; for(int i=0;i<k;i++)q*=p;
 ll fd,fd1; fib_pair(d,q,&fd,&fd1);
 ll fdm1=(fd1-fd+q)%q;
 ll entries[3]={(fdm1-1+q)%q,fd,(fd1-1+q)%q};
 int v1=k;
 for(int i=0;i<3;i++){
  int v=(entries[i]==0)?k:vp_ll(entries[i],p);
  if(v<v1)v1=v;
 }
 if(v1>=k) return q*q;
 ll mod=1; for(int i=0;i<k+v1;i++)mod*=p;
 ll fd2,fd12; fib_pair(d,mod,&fd2,&fd12);
 ll Ld=(2*fd12%mod-fd2+mod)%mod;
 ll det=(1+((d%2==0)?1:-1)-Ld)%mod; if(det<0)det+=mod;
 int vdet=(det==0)?k+v1:vp_ll(det,p);
 int exp=v1+((vdet-v1<k)?(vdet-v1>0?vdet-v1:0):k);
 ll r=1; for(int i=0;i<exp;i++)r*=p;
 return r;
}
typedef struct{int n;int pi;int *t;ll *cnt;} Hist;
static Hist* make_hist(int p,int k){
 int pi=pisano_pp(p,k);
 int divs[4096]; int nd=gen_divisors(pi,divs);
 ll *N=malloc(nd*sizeof(ll)); ll *e=malloc(nd*sizeof(ll));
 for(int i=0;i<nd;i++){
  N[i]=N_pp(p,k,divs[i]);
  e[i]=N[i];
  for(int j=0;j<i;j++) if(divs[i]%divs[j]==0) e[i]-=e[j];
 }
 Hist*h=malloc(sizeof(Hist)); h->pi=pi; h->t=malloc(nd*sizeof(int)); h->cnt=malloc(nd*sizeof(ll)); h->n=0;
 for(int i=0;i<nd;i++) if(e[i]>0){h->t[h->n]=divs[i];h->cnt[h->n]=e[i];h->n++;}
 free(N);free(e);
 return h;
}
static ll hist_s_mod(Hist*h){
 ll s=0;
 for(int i=0;i<h->n;i++){
  ll t=h->t[i]%MOD;
  s=(s+(ll)((i128)t*t%MOD*(h->cnt[i]%MOD)%MOD))%MOD;
 }
 return s;
}
static int igcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
 int M=atoi(argv[1]);
 int LIM=2000005;
 spf=calloc(LIM+1,sizeof(int));
 for(int i=2;i<=LIM;i++){ if(!spf[i]){spf[i]=i; if((ll)i*i<=LIM) for(ll j=(ll)i;j<=LIM;j+=i) if(!spf[j])spf[j]=i; } }
 spf[1]=1;
 // fix spf for primes > sqrt: already set when i reached? loop sets spf[i]=i if unset
 int half=M/2;
 Hist** hist=calloc(M+1,sizeof(Hist*));
 ll *s_pp=malloc((M+1)*sizeof(ll));
 for(int i=0;i<=M;i++)s_pp[i]=-1;
 // prime powers q<=half
 for(int p=2;p<=half;p++) if(spf[p]==p){
  hist[p]=make_hist(p,1); s_pp[p]=hist_s_mod(hist[p]);
  ll q=(ll)p*p; int k=2;
  while(q<=half){ hist[q]=make_hist(p,k); s_pp[q]=hist_s_mod(hist[q]); if(q>half/p)break; q*=p;k++; }
 }
 // timestamp arrays for lcm combining
 int VIS=30000005;
 int *vis=calloc(VIS,sizeof(int)); ll *acc=malloc(VIS*sizeof(ll));
 int stamp=1;
 ll total=0;
 int maxlcm=0;
 static int curT[16384],newT[16384]; static ll curC[16384];
 for(int m=1;m<=M;m++){
  ll sm;
  if(m==1){sm=1;}
  else if(spf[m]==m && m>half){
   Hist*h=make_hist(m,1); sm=hist_s_mod(h);
   free(h->t);free(h->cnt);free(h);
  }else{
   // factor into prime powers
   int comps[16],nc=0,x=m;
   while(x>1){int p=spf[x],q=1;while(x%p==0){x/=p;q*=p;}comps[nc++]=q;}
   if(nc==1){
    if(s_pp[m]>=0) sm=s_pp[m];
    else {int p=spf[m],k=0,x=m; while(x%p==0){x/=p;k++;} Hist*h=make_hist(p,k); sm=hist_s_mod(h); free(h->t);free(h->cnt);free(h);}
   }
   else{
    Hist*h0=hist[comps[0]];
    int curN=h0->n;
    for(int i=0;i<curN;i++){curT[i]=h0->t[i];curC[i]=h0->cnt[i];}
    for(int ci=1;ci<nc;ci++){
     Hist*h=hist[comps[ci]];
     ++stamp; int newN=0;
     for(int i=0;i<curN;i++){
      for(int j=0;j<h->n;j++){
       int l=curT[i]/igcd(curT[i],h->t[j])*h->t[j];
       if(l>maxlcm)maxlcm=l;
       if(l>=VIS){fprintf(stderr,"lcm too big %d m=%d\n",l,m);return 1;}
       if(vis[l]!=stamp){vis[l]=stamp;acc[l]=0;newT[newN++]=l;}
       acc[l]+=curC[i]*h->cnt[j];
      }
     }
     curN=newN;
     for(int i=0;i<curN;i++){curT[i]=newT[i];curC[i]=acc[newT[i]];}
    }
    sm=0;
    for(int i=0;i<curN;i++){
     ll t=curT[i]%MOD;
     sm=(sm+(ll)((i128)t*t%MOD*(curC[i]%MOD)%MOD))%MOD;
    }
   }
  }
  total+=sm; if(total>= (1LL<<62)) total%=MOD;
 }
 printf("%lld\n",total%MOD);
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
        out = subprocess.run([exe, "1000000"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

"""Problem 585: Count denestable nested square roots sqrt(x+sqrt(y)+sqrt(z)) with x <= 5*10^6.
https://projecteuler.net/problem=585
Approach: Collecting a denested value by squarefree kernel, its square has at
most two irrational kernel terms only for support size two (sqrt(p)+sqrt(q),
pq non-square) or four (sqrt(p)+sqrt(q)+sqrt(r)-sqrt(d) with pd=qr, p largest,
d smallest, and four distinct kernels). The four-term quadruples are counted
through parameters p=xy, q=xz, r=yw, d=zw with x>w, y>z, gcd(y,z)=1 and
(x+w)(y+z) <= n: all such tuples are summed with a totient prefix table, the
three kernel-collision types are subtracted (two by direct summations, the
third by grouping coprime pairs by the kernel of their product), and the
result is halved for the q/r swap. A compiled helper does the counting.
"""
import os
import subprocess
import tempfile

C_CODE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int N;
static unsigned char *gcdtab; static int GMAX;
static int *phi_;
static signed char *mu_;
static unsigned char *comp_;
static long long *Sphi;
static int *Qpref;
static int *sqfree_list; static int nsq=0;
static long long FA(long long M){ if(M<3)return 0; return ((M-1)/2)*(M/2); }
static int igcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int cmpint(const void *a,const void *b){int x=*(int*)a,y=*(int*)b;return (x>y)-(x<y);}
static int upper_bound(int *arr,int n,int val){int lo=0,hi=n;while(lo<hi){int mid=(lo+hi)/2;if(arr[mid]<=val)lo=mid+1;else hi=mid;}return lo;}

int main(int argc,char**argv){
 N=atoi(argv[1]);
 phi_=malloc((N+1)*sizeof(int)); mu_=malloc(N+1); comp_=calloc(N+1,1);
 int *primes=malloc(400000*sizeof(int)); int np=0;
 phi_[1]=1; mu_[1]=1;
 for(int i=2;i<=N;i++){
   if(!comp_[i]){primes[np++]=i;phi_[i]=i-1;mu_[i]=-1;}
   for(int j=0;j<np;j++){
     long long v=(long long)i*primes[j]; if(v>N)break;
     comp_[v]=1;
     if(i%primes[j]==0){phi_[v]=phi_[i]*primes[j];mu_[v]=0;break;}
     phi_[v]=phi_[i]*(primes[j]-1);mu_[v]=-mu_[i];
   }
 }
 Sphi=malloc((N+1)*sizeof(long long)); Qpref=malloc((N+1)*sizeof(int));
 Sphi[0]=0;Qpref[0]=0;
 sqfree_list=malloc((N+1)*sizeof(int));
 for(int i=1;i<=N;i++){
   Sphi[i]=Sphi[i-1]+(i>2?phi_[i]/2:0);
   Qpref[i]=Qpref[i-1]+(mu_[i]!=0);
   if(mu_[i]!=0)sqfree_list[nsq++]=i;
 }
 // T
 long long T=0;
 for(int A=3;A<=N/3;A++) T+=(long long)((A-1)/2)*Sphi[N/A];
 // I
 long long I=0;
 for(int a=2;a*a+1<=N/3;a++)for(int b=1;b<a;b++){
   int s=a*a+b*b; if(s>N/3)continue; if(igcd(a,b)!=1)continue;
   I+=FA(N/s);
 }
 // II
 long long II=0;
 for(int a=2;a*a+1<=N/3;a++)for(int b=1;b<a;b++){
   int s=a*a+b*b; if(s>N/3)continue;
   int kmax=N/(3*s);
   for(int i=0;i<nsq && sqfree_list[i]<=kmax;i++){
     int k=sqfree_list[i];
     II+=Sphi[N/(k*s)];
   }
 }
 // J
 int Amax=N/5;
 long long *cntA=calloc(Amax+1,sizeof(long long));
 for(int c=2;c*c+1<=Amax;c++)for(int d=1;d<c;d++){
   int s=c*c+d*d; if(s>Amax)continue;
   int kmax=Amax/s;
   for(int i=0;i<nsq && sqfree_list[i]<=kmax;i++)cntA[sqfree_list[i]*s]++;
 }
 long long *prefA=malloc((Amax+1)*sizeof(long long)); prefA[0]=0;
 for(int i=1;i<=Amax;i++)prefA[i]=prefA[i-1]+cntA[i];
 long long J=0;
 for(int a=2;a*a+1<=N/5;a++)for(int b=1;b<a;b++){
   int s=a*a+b*b; if(s>N/5)continue; if(igcd(a,b)!=1)continue;
   int lim=N/s; if(lim>Amax)lim=Amax;
   J+=prefA[lim];
 }
 // F2
 long long E=0;
 for(int a=1;a*a+ (a+1)*(a+1)<=N;a++)for(int b=a+1;;b++){
   int s=a*a+b*b; if(s>N)break;
   E+=Qpref[N/s];
 }
 long long F2=FA(N)-E;
 // III
 int S0=(int)sqrt((double)N); while((S0+1)*(S0+1)<=N)S0++; while(S0*S0>N)S0--;
 // kernel up to S0
 int *kernel=malloc((S0+1)*sizeof(int));
 for(int i=1;i<=S0;i++){int x=i,r=1;for(int p=2;p*p<=x;p++){int e=0;while(x%p==0){x/=p;e++;}if(e%2)r*=p;}if(x>1)r*=x;kernel[i]=r;}
 int Tmax=N/4+1;
 unsigned char *marked=calloc(Tmax+1,1);
 for(int X=2;X<S0;X++)for(int W=1;W<X;W++){
   if(X+W>S0)continue; if(igcd(X,W)!=1)continue;
   int t=kernel[X]*kernel[W]; if(t<=Tmax)marked[t]=1;
 }
 int *tlist=malloc((Tmax+1)*sizeof(int)); int nt=0;
 for(int t=1;t<=Tmax;t++)if(marked[t])tlist[nt++]=t;
 // spf up to Tmax
 int *spf=malloc((Tmax+1)*sizeof(int));
 for(int i=0;i<=Tmax;i++)spf[i]=i;
 for(int i=2;(long long)i*i<=Tmax;i++)if(spf[i]==i)for(int j=i*i;j<=Tmax;j+=i)if(spf[j]==j)spf[j]=i;
 // gcd table up to 2000
 GMAX=2000;
 gcdtab=malloc((GMAX+1)*(GMAX+1));
 for(int i=0;i<=GMAX;i++)for(int j=0;j<=GMAX;j++)gcdtab[i*(GMAX+1)+j]=(igcd(i,j)==1);
 // prime factors up to GMAX
 int pf[2001][6]; int npf[2001];
 for(int i=2;i<=GMAX;i++){int x=i,c=0;for(int p=2;p*p<=x;p++)if(x%p==0){pf[i][c++]=p;while(x%p==0)x/=p;}if(x>1)pf[i][c++]=x;npf[i]=c;}
 npf[1]=0;
 long long III=0;
 #pragma omp parallel reduction(+:III)
 {
  int *L=NULL; int cap=0;
  #pragma omp for schedule(dynamic,64)
  for(int ti=0;ti<nt;ti++){
   int t=tlist[ti];
   long long Smax=(long long)(N/(2.0*sqrt((double)t)));
   while(4LL*t*(Smax+1)*(Smax+1)<=(long long)N*N)Smax++;
   while(4LL*t*Smax*Smax>(long long)N*N)Smax--;
   if(Smax>N/3)Smax=N/3;
   // divisors of t
   int primes[8],exps[8],nf=0; int tt=t;
   while(tt>1){int p=spf[tt],e=0;while(tt%p==0){tt/=p;e++;}primes[nf]=p;exps[nf]=e;nf++;}
   int divs[256]; int nd=1;divs[0]=1;
   for(int i=0;i<nf;i++){int cur=nd;long long mult=1;for(int k=1;k<=exps[i];k++){mult*=primes[i];for(int j=0;j<cur;j++)divs[nd++]=divs[j]*mult;}}
   int n=0;
   for(int di=0;di<nd;di++){
     int k1=divs[di],k2=t/k1;
     int amax=(int)sqrt((double)(Smax-k2)/k1);
     for(int a=1;a<=amax;a++){
       // gcd(a,k2)=1
       int ok=1; for(int i=0;i<npf[a];i++)if(k2%pf[a][i]==0){ok=0;break;}
       if(!ok)continue;
       long long X=(long long)k1*a*a;
       long long rem=Smax-X;
       int bmax=(int)sqrt((double)rem/k2);
       // W<X
       int bmax2=(int)sqrt((double)(X-1)/k2);
       if(bmax2<bmax)bmax=bmax2;
       for(int b=1;b<=bmax;b++){
         if(a<=GMAX && b<=GMAX && !gcdtab[a*(GMAX+1)+b])continue;
         int ok2=1; for(int i=0;i<npf[b];i++)if(k1%pf[b][i]==0){ok2=0;break;}
         if(!ok2)continue;
         long long s=X+(long long)k2*b*b;
         if(n>=cap){cap=cap?cap*2:1024;L=realloc(L,cap*sizeof(int));}
         L[n++]=(int)s;
       }
     }
   }
   if(n==0)continue;
   qsort(L,n,sizeof(int),cmpint);
   int small=upper_bound(L,n,S0);
   long long contrib=0;
   for(int i=0;i<small;i++){
     int a=L[i]; int K=N/a;
     long long S=0;
     int vmax=K/L[0];
     int v=1;
     while(v<=vmax){
       int q=K/v;
       int v2=K/q; if(v2>vmax)v2=vmax;
       S+=(long long)(v2-v+1)*upper_bound(L,n,q);
       v=v2+1;
     }
     contrib+=2*S;
   }
   for(int i=0;i<small;i++)for(int j=0;j<small;j++)contrib-=N/(L[i]*L[j]);
   III+=contrib;
  }
  free(L);
 }
 long long F4=(T-I-II-III+2*J)/2;
 printf("%lld\n",F2+F4);
 return 0;
}
'''


def solve(limit=5000000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "denest.c")
        binary = os.path.join(tmp, "denest")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source, "-lm"],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output([binary, str(limit)], text=True, env=env)
    return int(output)


if __name__ == "__main__":
    print(solve())

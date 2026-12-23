"""Problem 925: Sum of next digit permutations of squares up to (10^16)^2.
Approach: Write B(n^2)=n^2+d(n) and split n=m*10^t with 10 not dividing m.
If the next-permutation pivot in m^2 leaves suffix data (p,q,S,S'), then
d(n)=100^t*((q-p)*10^s-S)+S', where s is the suffix length.  For m>10^6 the
pivot is usually found from the last six digits of m^2, i.e. from m modulo
10^6; residue classes whose last k digits are nonincreasing are split by a
factor of ten, up to k=16, where the remaining classes are single values of
m handled directly.  Counts of each terminal class over all t are summed in
closed form.  The same code with 10^E in place of 10^16 reproduces the given
T(10) and T(100), and T(10^6) by brute force; changing the initial level
from 10^6 to 10^5 gives the same final value.
Answer: 400034379
Link: https://projecteuler.net/problem=925
"""
import subprocess, tempfile, os

C_CODE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long ull;
typedef __int128 i128;
static const long long MOD=1000000007LL;
static const int E=16;
static ull direct_limit;
static long long pow10mod[64],pow100mod[64],geom100[64];
static long long answer_diff=0;
static long long mod_norm(i128 x){long long r=(long long)(x%MOD);if(r<0)r+=MOD;return r;}
static void add_mod(long long v){answer_diff=(answer_diff+v)%MOD;if(answer_diff<0)answer_diff+=MOD;}
/* suffix data from rd[0..pivot], pivot>=1, rd[pivot]<rd[pivot-1], suffix nondecreasing from right */
static void suffix_data(int *rd,int pivot,long long *Amod,long long *Sprime_mod){
  int p=rd[pivot];
  int q=10;
  for(int i=0;i<pivot;i++) if(rd[i]>p && rd[i]<q) q=rd[i];
  long long Smod=0;
  for(int i=pivot-1;i>=0;i--) Smod=(Smod*10+rd[i])%MOD;
  // remaining digits: suffix digits with one q replaced by p, sorted ascending
  int rem[40],nr=0; int replaced=0;
  for(int i=0;i<pivot;i++){
    int d=rd[i];
    if(d==q && !replaced){d=p;replaced=1;}
    rem[nr++]=d;
  }
  for(int i=0;i<nr;i++)for(int j=i+1;j<nr;j++)if(rem[j]<rem[i]){int t=rem[i];rem[i]=rem[j];rem[j]=t;}
  long long Sp=0; for(int i=0;i<nr;i++)Sp=(Sp*10+rem[i])%MOD;
  *Sprime_mod=Sp;
  *Amod=mod_norm((i128)(q-p)*pow10mod[pivot]-Smod);
}
static void add_direct_m(ull m){
  // m not divisible by10, contribution sum over t with m<=10^{E-t}
  int tmax=-1;
  ull pow10=1;
  for(int t=0;t<=E;t++){
    ull Nt=1; for(int i=0;i<E-t;i++)Nt*=10ULL;
    if(m<=Nt)tmax=t;
  }
  if(tmax<0)return;
  i128 x=(i128)m*m;
  int rev[40],rl=0;
  if(x==0)rev[rl++]=0;
  while(x>0){rev[rl++]=(int)(x%10);x/=10;}
  int rd[40]; for(int i=0;i<rl;i++)rd[i]=rev[i]; // rd[0]=units
  int pivot=-1;
  for(int i=1;i<rl;i++) if(rd[i]<rd[i-1]){pivot=i;break;}
  if(pivot<0){
    long long Amod=mod_norm(-(i128)(m%MOD)*(m%MOD));
    add_mod(Amod*geom100[tmax]%MOD);
  }else{
    long long Amod,Sp;
    suffix_data(rd,pivot,&Amod,&Sp);
    add_mod((Amod*geom100[tmax]+Sp*(tmax+1))%MOD);
  }
}
static void add_terminal(ull r,int k,long long Amod,long long Sp){
  int T1=E-k;
  long long delta=(r<=direct_limit)?1:0;
  // sums t=0..T1
  long long sumA=0,sumS=0;
  for(int t=0;t<=T1;t++){
    long long cnt_mod=(pow10mod[E-k-t]-delta+MOD)%MOD;
    sumA=(sumA+cnt_mod*pow100mod[t])%MOD;
    sumS=(sumS+cnt_mod)%MOD;
  }
  add_mod((Amod*sumA+Sp*sumS)%MOD);
  if(r>direct_limit){
    int tmax=-1;
    for(int t=0;t<=E;t++){
      ull Nt=1; for(int i=0;i<E-t;i++)Nt*=10ULL;
      if(r<=Nt)tmax=t;
    }
    if(tmax>T1){
      long long geom=0;
      for(int t=T1+1;t<=tmax;t++)geom=(geom+pow100mod[t])%MOD;
      add_mod((Amod*geom+Sp*(tmax-T1))%MOD);
    }
  }
}
typedef struct{ull r;unsigned char rd[16];} Bad;
int main(int argc,char**argv){
 int d0=atoi(argv[1]);
 direct_limit=1; for(int i=0;i<d0;i++)direct_limit*=10ULL;
 pow10mod[0]=1; for(int i=1;i<64;i++)pow10mod[i]=pow10mod[i-1]*10%MOD;
 pow100mod[0]=1; for(int i=1;i<64;i++)pow100mod[i]=pow100mod[i-1]*100%MOD;
 geom100[0]=1; for(int i=1;i<64;i++)geom100[i]=(geom100[i-1]+pow100mod[i])%MOD;
 // direct m
 for(ull m=1;m<=direct_limit;m++){
   if(m%10==0)continue;
   add_direct_m(m);
 }
 // initial level k=d0, modulus=direct_limit
 int k0=d0;
 ull M0=direct_limit;
 Bad *bad=NULL; size_t nbad=0,badcap=0;
 for(ull r=1;r<M0;r++){
   if(r%10==0)continue;
   ull sq=(ull)(((i128)r*r)%M0);
   int rd[16]; ull t=sq;
   for(int i=0;i<k0;i++){rd[i]=(int)(t%10);t/=10;}
   int pivot=-1;
   for(int i=1;i<k0;i++) if(rd[i]<rd[i-1]){pivot=i;break;}
   if(pivot>=0){
     long long Amod,Sp; suffix_data(rd,pivot,&Amod,&Sp);
     add_terminal(r,k0,Amod,Sp);
   }else{
     if(nbad>=badcap){badcap=badcap?badcap*2:10000;bad=realloc(bad,badcap*sizeof(Bad));}
     bad[nbad].r=r; for(int i=0;i<k0;i++)bad[nbad].rd[i]=rd[i]; nbad++;
   }
 }
 for(int k=k0+1;k<=E;k++){
   ull Mprev=1; for(int i=0;i<k-1;i++)Mprev*=10ULL;
   ull M=Mprev*10ULL;
   Bad *newbad=NULL; size_t nnew=0,newcap=0;
   for(size_t bi=0;bi<nbad;bi++){
     ull rprev=bad[bi].r;
     for(int j=0;j<10;j++){
       ull r=rprev+(ull)j*Mprev;
       if(r%10==0)continue;
       ull sq=(ull)(((i128)r*r)%M);
       int rd[16];
       for(int i=0;i<k-1;i++)rd[i]=bad[bi].rd[i];
       rd[k-1]=(int)(sq/Mprev%10);
       if(rd[k-1]<rd[k-2]){
         long long Amod,Sp; suffix_data(rd,k-1,&Amod,&Sp);
         add_terminal(r,k,Amod,Sp);
       }else{
         if(nnew>=newcap){newcap=newcap?newcap*2:10000;newbad=realloc(newbad,newcap*sizeof(Bad));}
         newbad[nnew].r=r; for(int i=0;i<k;i++)newbad[nnew].rd[i]=rd[i]; nnew++;
       }
     }
   }
   free(bad);bad=newbad;nbad=nnew;
 }
 // bad at k=E: each r is a specific m (if >direct_limit)
 for(size_t i=0;i<nbad;i++){
   ull m=bad[i].r;
   if(m>direct_limit && m%10!=0) add_direct_m(m);
 }
 // sum n^2 for n=1..10^E modulo MOD
 long long nmod=pow10mod[E];
 long long sum_sq=nmod*(nmod+1)%MOD*((2*nmod+1)%MOD)%MOD;
 sum_sq=sum_sq*166666668LL%MOD;
 printf("%lld\n",(sum_sq+answer_diff)%MOD);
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
        out = subprocess.run([exe, "6"], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

"""Shifted Pythagorean Triples.

S(100,10^8), the number of primitive triples p<=q<=r with perimeter
at most 10^8 and 0<=r^2-p^2-q^2<=100.

Approach: for k=0 use Euclid's parametrisation.  For k>=1, Mobius
inversion over the gcd reduces to counting all (not necessarily
primitive) triples with r^2-p^2-q^2=k.  Substituting u=r-q, v=r-p,
t=p+q-r gives 2uv-t^2=k and perimeter 3t+2u+2v; the cases t<0 have
pq<k/2 and are brute-forced.  For t>=0, with A=2u, the matrix
[[A,t],[t,v]] is a positive definite binary quadratic form of
determinant k with A even, A<=2v and A+2v+3t<=N.  Such matrices are
counted through the reduced forms of discriminant -4k: a matrix is
M^T F0 M for a reduced form F0, the first column alpha of M is a
primitive vector with A=f0(alpha), and t runs over a single residue
class modulo A determined by alpha.  Enumerating alpha in the ellipse
f0(alpha)<=N/4 (with parity, coprimality and modular-inverse tables)
and counting the admissible t values, divided by the automorphism
factor of F0, gives the count.  A C helper with OpenMP does this; it
reproduces P_0(10^4)=703, P_20(10^4)=1979 and S(10,10^4)=10956.

Answer: 1315965924
https://projecteuler.net/problem=730
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef long long ll;
typedef unsigned long long ull;
static unsigned char *coprime_tab;
static unsigned short *inv_tab;
static const int MAXC=5000;
static inline int is_coprime(int m,int n){
    if(m==1) return 1;
    if(n==0) return 0;
    if(n<0)n=-n;
    if(m>MAXC||n>MAXC){
        int a=m,b=n; while(b){int t=a%b;a=b;b=t;} return a==1;
    }
    return coprime_tab[(size_t)m*(MAXC+1)+n];
}
static inline ll isqrt128(__int128 x){
    ll r=(ll)sqrt((double)x);
    while((__int128)(r+1)*(r+1)<=x)r++;
    while((__int128)r*r>x)r--;
    return r;
}
static inline ll count_t(ll A,ll r,ll k,ll N){
    /* Count t = r mod A, t >= first, with A*A+2k+2t*t+3At <= AN.
       The quadratic bound gives t <= (sqrt(A*A-16k+8AN)-3A)/4. */
    ll first=r;
    if(2*first*first < A*A-2*k) first+=A;
    __int128 disc=(__int128)A*A-16*k+(__int128)8*A*N;
    if(disc<0) return 0;
    ll tmax=(isqrt128(disc)-3*A)/4;
    if(tmax<first) return 0;
    return 1+(tmax-first)/A;
}
static ull all_k(ll N,int k){
    ll Amax=N/4+10;
    ull total=0;
    /* t<0 brute */
    for(ll p=1;p*p<k;p++){
        for(ll q=p;2*p*q<k;q++){
            ll r2=p*p+q*q+k;
            ll r=sqrt((double)r2);
            while((r+1)*(r+1)<=r2)r++;
            while(r*r>r2)r--;
            if(r*r==r2 && r>=q && p+q+r<=N) total++;
        }
    }
    /* reduced forms */
    for(int a=1;3*a*a<=4*k;a++){
        for(int b0=-a;b0<=a;b0++){
            if(abs(2*b0)>a) continue;
            if((k+b0*b0)%a) continue;
            int c=(k+b0*b0)/a;
            if(c<a) continue;
            if((abs(2*b0)==a||a==c)&&b0<0) continue;
            int mult=1;
            int aut_half=1;
            if(a==c&&b0==0) aut_half=2;
            else if(a==c&&abs(2*b0)==a) aut_half=3;
            ull form_count=0;
            /* alpha=(0,1) */
            if(c%2==0){
                ll r=(-(ll)b0)%c; if(r<0)r+=c;
                form_count += count_t(c,r,k,N);
            }
            ll mmax=sqrt((double)c*Amax/k)+1;
            for(ll m=1;m<=mmax;m++){
                double disc=(double)c*Amax-(double)k*m*m;
                if(disc<0) continue;
                double sq=sqrt(disc);
                ll n_lo=(ll)ceil((-b0*m-sq)/c);
                ll n_hi=(ll)floor((-b0*m+sq)/c);
                if(b0==0 && n_lo<0) n_lo=0;
                int step;
                if(c%2==0){
                    if( (a*m*m)%2 ) continue;
                    step=1;
                }else{
                    step=2;
                    int need=(int)((a*m*m)&1LL);
                    int par=(int)(((n_lo%2)+2)%2);
                    if(par!=need) n_lo++;
                }
                ll n=n_lo;
                ll A=a*m*m+2LL*b0*m*n+(ll)c*n*n;
                ll delta=(ll)c*(2*n*step+step*step)+2LL*b0*m*step;
                for(;n<=n_hi;n+=step){
                    if(A>0 && A<=Amax && (A%2==0) && is_coprime((int)m,(int)n)){
                        ll p0;
                        if(m==1) p0=0;
                        else{
                            ll nmod=((n%m)+m)%m;
                            int inv=inv_tab[(size_t)m*(MAXC+1)+nmod];
                            p0=(m-inv)%m;
                        }
                        ll t00=(p0*A + b0*m + (ll)c*n)/m;
                        ll r=t00;
                        while(r<0)r+=A;
                        while(r>=A)r-=A;
                        ll cnt=count_t(A,r,k,N);
                        if(b0==0 && n>0){
                            ll r2=(A-r)%A;
                            cnt += count_t(A,r2,k,N);
                        }
                        form_count += cnt;
                    }
                    A+=delta;
                    delta += 2LL*c*step*step;
                }
            }
            if(form_count%aut_half!=0){
                fprintf(stderr,"aut divisibility fail k=%d form %d %d %d count %llu aut_half %d\n",k,a,b0,c,form_count,aut_half);
                exit(1);
            }
            total += (ull)mult*(form_count/aut_half);
        }
    }
    return total;
}

static int mu_small(int n){
    int result=1;
    for(int p=2;p*p<=n;p++){
        if(n%p==0){
            int cnt=0;
            while(n%p==0){n/=p;cnt++;}
            if(cnt>1)return 0;
            result=-result;
        }
    }
    if(n>1)result=-result;
    return result;
}
static ull p0_count(ll N){
    ull total=0;
    for(ll m=2;2*m*(m+1)<=N;m++){
        ll nmax=N/(2*m)-m;
        if(nmax>=m)nmax=m-1;
        for(ll n=1;n<=nmax;n++){
            if( ((m-n)&1)==0) continue;
            ll a=m,b=n; while(b){ll t=a%b;a=b;b=t;}
            if(a==1) total++;
        }
    }
    return total;
}
typedef struct { ll Nd; int k; int mu; } Task;
static __int128 S_of(int m,ll N){
    Task tasks[512]; int nt=0;
    for(int d=1;d*d<=m;d++){
        int mu=mu_small(d);
        if(mu==0)continue;
        for(int k=1;k<=m/(d*d);k++){
            tasks[nt++]=(Task){N/d,k,mu};
        }
    }
    __int128 total=p0_count(N);
    #pragma omp parallel reduction(+:total)
    {
        #pragma omp for schedule(dynamic,1)
        for(int i=0;i<nt;i++){
            total += (__int128)tasks[i].mu * all_k(tasks[i].Nd,tasks[i].k);
        }
    }
    return total;
}
int main(void){
    coprime_tab=malloc((size_t)(MAXC+1)*(MAXC+1));
    memset(coprime_tab,1,(size_t)(MAXC+1)*(MAXC+1));
    for(int d=2;d<=MAXC;d++)
        for(int m=d;m<=MAXC;m+=d)
            for(int n=d;n<=MAXC;n+=d)
                coprime_tab[(size_t)m*(MAXC+1)+n]=0;
    inv_tab=calloc((size_t)(MAXC+1)*(MAXC+1),sizeof(unsigned short));
    for(int m=2;m<=MAXC;m++){
        inv_tab[(size_t)m*(MAXC+1)+1]=1;
        for(int a=2;a<m;a++){
            if(!coprime_tab[(size_t)m*(MAXC+1)+a]) continue;
            int old_r=a, r=m, old_s=1, s=0;
            while(r){
                int q=old_r/r;
                int tmp=r; r=old_r-q*r; old_r=tmp;
                tmp=s; s=old_s-q*s; old_s=tmp;
            }
            int inv=old_s%m; if(inv<0)inv+=m;
            inv_tab[(size_t)m*(MAXC+1)+a]=(unsigned short)inv;
        }
    }
    if(p0_count(10000)!=703) return 1;
    if(all_k(10000,20)-all_k(5000,5)!=1979) return 1;
    if(S_of(10,10000)!=10956) return 1;
    __int128 ans=S_of(100,100000000LL);
    char buf[64]; int pos=0; char rev[64]; int rp=0;
    if(ans==0) buf[pos++]='0';
    while(ans>0){ rev[rp++]='0'+(int)(ans%10); ans/=10; }
    while(rp) buf[pos++]=rev[--rp];
    buf[pos]=0;
    printf("%s\n",buf);
    return 0;
}

"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", "-fopenmp", src,
                        "-o", exe, "-lm"], check=True)
        ans = int(subprocess.check_output([exe], text=True))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

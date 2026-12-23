"""Problem 931: Sum over n<=10^12 of totient-graph weights of divisor lattices.
Approach: If n has prime factorisation with exponents e_p, summing the edge
weights over the divisor graph gives t(n) as a sum over p and 1<=e<=e_p of
u(p,e)*n/p^e, where u(p,1)=p-2 and u(p,e)=p-1 for e>1.  Swapping the order
of summation, T(N) is a sum over prime powers q=p^e<=N of
u(p,e)*(floor(N/q))(floor(N/q)+1)/2.  Prime powers with e>=2 and primes
p<=10^6 are enumerated directly; for larger primes floor(N/p) takes only
values below 10^6, so a Min_25 sieve in an embedded C helper supplies prime
counts and prime sums over the corresponding intervals.  The formula gives
t(45)=52, T(10)=26 and T(100)=5282, and agrees with direct enumeration at
N=10^6.
Answer: 128856311
Link: https://projecteuler.net/problem=931
"""
import subprocess, tempfile, os

C_CODE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll;
typedef __int128 i128;
static const ll MOD=715827883LL;
static ll mod_norm(i128 x){ll r=(ll)(x%MOD);if(r<0)r+=MOD;return r;}
int main(int argc,char**argv){
 ll N=atoll(argv[1]);
 ll B=argc>2?atoll(argv[2]):1000000LL;
 ll LIM=1000000;
 while((LIM+1)*(LIM+1)<=N)LIM++;
 while(LIM*LIM>N)LIM--;
 // sieve primes up to LIM
 int lim=(int)LIM;
 char *comp=calloc(lim+1,1);
 int *primes=malloc((lim+1)*sizeof(int)); int pcnt=0;
 for(int i=2;i<=lim;i++)if(!comp[i]){primes[pcnt++]=i; if((ll)i*i<=lim)for(ll j=(ll)i*i;j<=lim;j+=i)comp[j]=1;}
 ll ans=0;
 // prime powers e>=2, and primes p<=B direct
 for(int i=0;i<pcnt;i++){
   ll p=primes[i];
   if(p<=B){
     ll y=N/p;
     ll S=mod_norm((i128)y*(y+1)/2);
     ans=(ans+mod_norm((i128)(p-2)*S))%MOD;
   }
   ll q=p*p;
   while(q<=N){
     ll y=N/q;
     ll S=mod_norm((i128)y*(y+1)/2);
     ans=(ans+mod_norm((i128)(p-1)*S))%MOD;
     if(q>N/p)break;
     q*=p;
   }
 }
 if(B<N){
   // Min_25 for pi(x), prime sum mod MOD, for x = N/k, k=1.. while x>B
   // values: distinct quotients
   int m=0;
   ll *vals=malloc((2*LIM+10)*sizeof(ll));
   for(ll l=1;l<=N;){
     ll q=N/l;
     vals[m++]=q;
     l=N/q+1;
   }
   // vals descending distinct quotients; reverse to ascending
   for(int i=0,j=m-1;i<j;i++,j--){ll t=vals[i];vals[i]=vals[j];vals[j]=t;}
   ll *cnt=malloc(m*sizeof(ll));
   ll *sum=malloc(m*sizeof(ll));
   for(int i=0;i<m;i++){cnt[i]=vals[i]-1; sum[i]=mod_norm((i128)vals[i]*(vals[i]+1)/2-1);}
   // index of x: binary search in vals (ascending)
   // For speed use mapping: if x<=LIM idx = lower_bound; else idx = m-1-(N/x)+1? Let's just binary search in inner loop maybe heavy.
   // Precompute idx_small[x] for x<=LIM, and for large x=N/k with k<=LIM idx_large[k]
   int *idx_small=malloc((LIM+1)*sizeof(int));
   int *idx_large=malloc((LIM+1)*sizeof(int));
   for(ll x=0;x<=LIM;x++){
     int lo=0,hi=m-1;
     while(lo<hi){int mid=(lo+hi)/2; if(vals[mid]<x)lo=mid+1;else hi=mid;}
     idx_small[x]=lo;
   }
   for(ll k=1;k<=LIM;k++){
     ll x=N/k; int lo=0,hi=m-1;
     while(lo<hi){int mid=(lo+hi)/2; if(vals[mid]<x)lo=mid+1;else hi=mid;}
     idx_large[k]=lo;
   }
   for(int pi=0;pi<pcnt;pi++){
     ll p=primes[pi];
     ll p2=p*p;
     if(p2>N)break;
     int idx_pminus1=idx_small[p-1];
     ll cnt_before=cnt[idx_pminus1];
     ll sum_before=sum[idx_pminus1];
     for(int i=m-1;i>=0;i--){
       ll x=vals[i];
       if(x<p2)break;
       ll y=x/p;
       int idy=(y<=LIM)?idx_small[y]:idx_large[N/y];
       cnt[i]-=cnt[idy]-cnt_before;
       sum[i]=mod_norm((i128)sum[i]-(i128)(p%MOD)*(sum[idy]-sum_before));
     }
   }
   // intervals for p>B: k=floor(N/p), k=1.. floor(N/(B+1))
   ll kmax=N/(B+1);
   for(ll k=1;k<=kmax;k++){
     ll hi=N/k;
     ll lo=N/(k+1)+1;
     if(lo<=B)lo=B+1;
     if(lo>hi)continue;
     int idhi=(hi<=LIM)?idx_small[hi]:idx_large[N/hi];
     int idlo=(lo-1<=LIM)?idx_small[lo-1]:idx_large[N/(lo-1)];
     ll pi_diff=cnt[idhi]-cnt[idlo];
     ll psum_diff=mod_norm((i128)sum[idhi]-sum[idlo]);
     ll S=mod_norm((i128)k*(k+1)/2);
     ll coeff=mod_norm((i128)psum_diff-2*(pi_diff%MOD));
     ans=(ans+coeff*S)%MOD;
   }
 }
 printf("%lld\n",mod_norm(ans));
 return 0;
}

'''


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run([exe, "1000000000000", "1000000"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

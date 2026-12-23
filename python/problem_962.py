"""Problem 962: Count integer triangles whose angle-bisector segment CE is integral.
Approach: With standard sides a<=b<=c, coordinates give
CE^2 = a^3 (a+b-c)(a+b+c) / (b (a+b)^2). Writing s=a+b, g=gcd(a,s),
a=gA, s=gS with gcd(A,S)=1, and A=alpha r^2 with alpha squarefree, integrality
of CE is equivalent to c=Sh and g^2-h^2=(S-A) alpha t^2 for some t>=1.
Setting u=g-h, v=g+h gives uv=(S-A) alpha t^2, perimeter S v<=10^6,
u<v, u and v of equal parity, and b<=c equivalent to A(u+v)>=2uS (which also
forces v>=3u and hence S^3<=2*10^12/3). The embedded C++ helper enumerates
S, A, t and the divisors u of (S-A) alpha t^2 in the required range, using a
smallest-prime-factor sieve for the factorisations.
Answer: 7259046
Link: https://projecteuler.net/problem=962
"""
import os
import subprocess
import tempfile

_CPP = r'''
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
 long long P=atoll(argv[1]);
 int LIM=1000000;
 vector<int> spf(LIM+1,0), primes;
 for(int i=2;i<=LIM;i++){ if(!spf[i]){spf[i]=i;primes.push_back(i);} for(int pr:primes){ long long v=1LL*i*pr; if(v>LIM)break; spf[v]=pr; if(pr==spf[i])break; } }
 auto factorize=[&](long long x, vector<pair<int,int>>& out){
   out.clear();
   while(x>1){int pr=spf[(int)x];int c=0;while(x%pr==0){x/=pr;c++;}out.push_back({pr,c});}
 };
 // alpha = squarefree part of A, precompute up to 10000
 int AMAX=10000;
 vector<int> alpha(AMAX+1,1);
 for(int a=2;a<=AMAX;a++){int x=a,al=1;while(x>1){int pr=spf[x];int c=0;while(x%pr==0){x/=pr;c++;}if(c&1)al*=pr;}alpha[a]=al;}
 long long ans=0;
 // S^3 <= 2 P^2 /3
 for(long long S=2; ;S++){
   __int128 lhs=(__int128)S*S*S*3; __int128 rhs=(__int128)2*P*P;
   if(lhs>rhs) break;
   long long Vmax=P/S;
   long long Mmax=Vmax*Vmax/3;
   for(long long A=1;A*2<=S;A++){
     if(std::gcd(A,S)!=1) continue;
     long long al=alpha[A];
     long long K=(S-A)*al;
     if(K>Mmax) continue;
     // factor K
     vector<pair<int,int>> facK; factorize(K,facK);
     for(long long t=1; K*t*t<=Mmax; t++){
       long long M=K*t*t;
       // merge exponents: facK + 2*fac(t)
       vector<pair<int,int>> fac=facK;
       long long x=t;
       while(x>1){int pr=spf[(int)x];int c=0;while(x%pr==0){x/=pr;c++;}
         bool found=false; for(auto &kv:fac) if(kv.first==pr){kv.second+=2*c;found=true;break;}
         if(!found) fac.push_back({pr,2*c});
       }
       long long umin=(M+Vmax-1)/Vmax;
       long long umax=sqrt((long double)M/3.0L);
       while((umax+1)*(umax+1)*3<=M) umax++;
       while(umax*umax*3>M) umax--;
       // generate divisors u in [umin,umax]
       vector<long long> divs={1};
       for(auto [pr,c]:fac){
         size_t sz=divs.size(); long long pw=1;
         for(int e=1;e<=c;e++){pw*=pr; for(size_t i=0;i<sz;i++){ long long d=divs[i]*pw; if(d<=umax) divs.push_back(d);} }
       }
       for(long long u:divs){
         if(u<umin) continue;
         if(M%u) continue;
         long long v=M/u;
         if(v<=u||v>Vmax) continue;
         if( (u&1)!=(v&1)) continue;
         if(A*(u+v) < 2*u*S) continue;
         ans++;
       }
     }
   }
 }
 cout<<ans<<"\n";
 return 0;
}
'''


def _count(perimeter):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.cpp")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(_CPP)
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, src],
                       check=True, capture_output=True)
        out = subprocess.run([exe, str(perimeter)], check=True,
                             capture_output=True, text=True)
        return int(out.stdout.strip())


def solve():
    return _count(1000000)


if __name__ == "__main__":
    print(solve())

"""Problem 949: Count word tuples for which Right wins the Left-vs-Right game.
Approach: For a word w define left/right stops (u,d) recursively: a single
letter has u=d=+1 for L and -1 for R; for longer w let a be the maximum d over
proper suffixes and b the minimum u over proper prefixes. If a<b the word is
cold with u=d the simplest dyadic strictly between a and b; otherwise it is
noncold with (u,d)=(a,b). Induction on the total length (a selective move
chooses, independently in each word, whether to trim it, so Left can realise
the sum of the u-values as the sum of d-values after her move, moving exactly
the noncold words to suffixes attaining a; the all-cold case uses that a cold
value is a multiple of its gap to the best suffix) shows Left, to move, wins
iff sum u > 0, or sum u = 0 with at least one noncold word. Hence Right wins
iff sum u < 0, or sum u = 0 with all words cold. The embedded C++ helper
computes (u,d,cold) for all binary words of length up to 20 (stops scaled by
2^19), forms the distribution of u and of cold u, and convolves each
distribution 7 times by array DP modulo 1001001011.
Answer: 726010935
Link: https://projecteuler.net/problem=949
"""
import os
import subprocess
import tempfile

_CPP = r'''
#include <bits/stdc++.h>
using namespace std;
const int SCALE=1<<19;
const long long MOD=1001001011LL;
vector<vector<int>> U,D;
vector<vector<char>> Cold;
long long floor_div(long long a,long long b){ if(b<0)a=-a,b=-b; if(a>=0)return a/b; return -((-a+b-1)/b); }
void build(int N){
 U.assign(N+1,{});D.assign(N+1,{});Cold.assign(N+1,{});
 U[1]={-SCALE,SCALE};D[1]=U[1];Cold[1]={1,1};
 for(int L=2;L<=N;L++){
   int size=1<<L; U[L].assign(size,0);D[L].assign(size,0);Cold[L].assign(size,0);
   for(int idx=0;idx<size;idx++){
     int A=-INT_MAX,B=INT_MAX;
     for(int i=1;i<L;i++){
       int suffix=idx&((1<<(L-i))-1);
       A=max(A,D[L-i][suffix]);
       int prefix=idx>>(L-i);
       B=min(B,U[i][prefix]);
     }
     if(A<B){
       Cold[L][idx]=1; int V=0;
       for(int e=0;e<20;e++){
         int step=SCALE>>e; if(step==0)step=1;
         long long cand=(floor_div(A,step)+1)*step;
         long long hi=floor_div(B-1,step)*step;
         if(cand<B){ V=(cand<=0&&hi>=0)?0:(cand>0?(int)cand:(int)hi); break; }
       }
       U[L][idx]=V;D[L][idx]=V;
     }else{ U[L][idx]=A;D[L][idx]=B; }
   }
 }
}
long long G(int n,int k,long long mod){
 // items total and cold
 map<int,long long> tot,cold;
 for(size_t i=0;i<U[n].size();i++){ tot[U[n][i]]++; if(Cold[n][i]) cold[U[n][i]]++; }
 auto dp_count=[&](map<int,long long>& items)->pair<long long,long long>{
   int g=0; for(auto &kv:items) g=std::gcd(g,abs(kv.first));
   if(g==0)g=1;
   vector<pair<int,long long>> it;
   int vmax=0; for(auto &kv:items){int v=kv.first/g; it.push_back({v,kv.second}); vmax=max(vmax,abs(v));}
   int range=k*vmax; int width=2*range+1; int off=range;
   vector<long long> dp(width,0),ndp(width,0);
   dp[off]=1; int cur=0;
   for(int step=0;step<k;step++){
     fill(ndp.begin(),ndp.end(),0);
     for(auto [v,c]:it){
       int shift=v;
       for(int s=-cur;s<=cur;s++){
         long long val=dp[s+off]; if(!val)continue;
         ndp[s+shift+off]+=val*c;
       }
     }
     cur+=vmax;
     if(mod) for(int i=0;i<width;i++) ndp[i]%=mod;
     dp.swap(ndp);
   }
   long long neg=0; for(int s=-range;s<0;s++){neg+=dp[s+off]; if(mod)neg%=mod;}
   return {neg,dp[off]};
 };
 auto a=dp_count(tot);
 auto b=dp_count(cold);
 long long ans=a.first+b.second;
 if(mod)ans%=mod;
 return ans;
}
int main(){
 build(20);
 cout<<G(2,3,0)<<" "<<G(4,3,0)<<" "<<G(8,5,0)<<" "<<G(20,7,MOD)<<"\n";
 return 0;
}
'''


def _run():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.cpp")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(_CPP)
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, src],
                       check=True, capture_output=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
        return [int(x) for x in out.stdout.split()]


def solve():
    g23, g43, g85, answer = _run()
    assert (g23, g43, g85) == (14, 496, 26359197010)
    return answer


if __name__ == "__main__":
    print(solve())

"""
Project Euler Problem 1018: Hex
https://projecteuler.net/problem=1018

Summary:
    Count games (move sequences until someone wins) on an 11x11 Hex
    board, modulo 1,000,000,007.  White connects the top and bottom
    sides, Black the left and right sides.

Approach:
    A game is determined by the winner's stone set W, the final stone
    x in W, the loser's stone set, and the orders in which the
    non-final stones were played.  W must connect top to bottom and
    x must be critical: W\\{x} must not connect.  By Hex duality the
    loser's stones then automatically never connect left to right,
    and no earlier position was already won.  If |W|=w and A_w counts
    pairs (W,x) as above, the number of games is
        sum_w A_w [ C(121-w,w-1) ((w-1)!)^2
                    + C(121-w,w) w! (w-1)! ],
    the two terms being White wins (loser has w-1 stones) and Black
    wins (loser has w stones).  Only w<=61 contributes.

    Put W' = W\\{x}.  Then W' does not connect top to bottom, but x
    bridges a top-connected component of W' to a bottom-connected
    component (with x itself counting as top/bottom if it lies on
    the top/bottom row).  We count pairs (x,W') by |W'| with a plug
    DP scanning cells row by row.  The frontier state is the
    connectivity partition of occupied frontier cells (hex adjacency:
    left/right, up/down, up-right/down-left), a special label for x
    while it is still in the frontier, and per-component flags
    N (touches top) and A (adjacent to x), plus global flags
    haveAN / haveAS recording a completed A+N / A+S component and
    whether x has been placed.  Counts are kept by |W'| (capped at
    60).  Two canonicalisations keep the state count near 800k:
    an A+N component immediately sets haveAN and drops its A flag
    (if it ever reaches the bottom row the state is rejected anyway
    for containing a top-bottom connection in W'), and similarly an
    A component touching the bottom row sets haveAS and drops A.
    States with no possible top connection, or with x placed and no
    possible A component to reach the bottom, are pruned.  At the
    end, states with a top-touching component in the last row are
    rejected, and the rest contribute to A_w iff haveAN and haveAS
    both hold.  The DP reproduces H(2)=24, H(3)=257760 and
    H(4)=10663950528000 (checked below modulo 1,000,000,007).

Answer:
    838306569

Link:
    https://projecteuler.net/problem=1018
"""

import os
import re
import subprocess
import tempfile

CPP_SOURCE = r"""
#include <bits/stdc++.h>
using namespace std;
const int MOD=1000000007;
long long modpow_ll(long long a,long long e,long long mod){long long r=1;a%=mod;while(e){if(e&1)r=r*a%mod;a=a*a%mod;e>>=1;}return r;}
struct StateInfo{int lab[11];int flags[12];bool xplaced,haveAN,haveAS;};
int Wglob;
inline unsigned __int128 encode_state(const StateInfo&s){
  unsigned __int128 k=0;
  for(int i=0;i<Wglob;i++)k|=(unsigned __int128)(s.lab[i]&15)<<(4*i);
  for(int l=1;l<=11;l++)k|=(unsigned __int128)(s.flags[l]&3)<<(44+2*(l-1));
  if(s.xplaced)k|=(unsigned __int128)1<<66;
  if(s.haveAN)k|=(unsigned __int128)1<<67;
  if(s.haveAS)k|=(unsigned __int128)1<<68;
  return k;
}
inline StateInfo decode_state(unsigned __int128 k){
  StateInfo s{};memset(s.lab,0,sizeof(s.lab));memset(s.flags,0,sizeof(s.flags));
  for(int i=0;i<Wglob;i++)s.lab[i]=(int)((k>>(4*i))&15);
  for(int l=1;l<=11;l++)s.flags[l]=(int)((k>>(44+2*(l-1)))&3);
  s.xplaced=(k>>66)&1;s.haveAN=(k>>67)&1;s.haveAS=(k>>68)&1;
  return s;
}
inline void canonicalize(StateInfo&s){
  int mp[16];memset(mp,-1,sizeof(mp));int nf[12]={0};int nxt=1;
  for(int i=0;i<Wglob;i++){
    int l=s.lab[i];if(l==0||l==15)continue;
    if(mp[l]==-1){mp[l]=nxt;nf[nxt]=s.flags[l];nxt++;}
    s.lab[i]=mp[l];
  }
  memset(s.flags,0,sizeof(s.flags));
  for(int l=1;l<nxt;l++)s.flags[l]=nf[l];
}
static inline uint64_t splitmix64(uint64_t x){
  x+=0x9e3779b97f4a7c15ULL;
  x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
  x=(x^(x>>27))*0x94d049bb133111ebULL;
  return x^(x>>31);
}
struct DestMap{
  vector<unsigned __int128> hkeys;
  vector<int> hidx;
  vector<unsigned __int128> keys;
  vector<int> counts; // flat rows stride
  int stride=0;
  size_t cap=0,mask=0;
  void init(size_t expected,int stride_){
    stride=stride_;
    cap=1024;while(cap<expected*3)cap*=2;
    mask=cap-1;
    hkeys.assign(cap,0);hidx.assign(cap,-1);
    keys.clear();keys.reserve(expected*2);
    counts.clear();counts.reserve(expected*2*stride);
  }
  // returns dest index, creating zero row if new
  inline int get_or_create(unsigned __int128 key){
    uint64_t h=splitmix64((uint64_t)key ^ ((uint64_t)(key>>64))*0x9e3779b97f4a7c15ULL);
    size_t pos=h&mask;
    while(true){
      int idx=hidx[pos];
      if(idx==-1){
        int nidx=(int)keys.size();
        hidx[pos]=nidx;hkeys[pos]=key;
        keys.push_back(key);
        counts.resize(counts.size()+stride,0);
        return nidx;
      }
      if(hkeys[pos]==key)return idx;
      pos=(pos+1)&mask;
    }
  }
};
int main(int argc,char**argv){
  int N=argc>1?atoi(argv[1]):11;Wglob=N;
  vector<unsigned __int128> cur_keys;
  vector<int> cur_counts;
  int cur_stride=1;
  StateInfo init{};memset(init.lab,0,sizeof(init.lab));memset(init.flags,0,sizeof(init.flags));
  init.xplaced=init.haveAN=init.haveAS=false;
  cur_keys.push_back(encode_state(init));cur_counts.push_back(1);
  int processed=0;
  for(int r=0;r<N;r++)for(int c=0;c<N;c++){
    int next_stride=min(processed+1,60)+1;
    auto process_range=[&](size_t begin,size_t end,DestMap&dest){
    for(size_t si=begin;si<end;si++){
      StateInfo s=decode_state(cur_keys[si]);
      const int* src=&cur_counts[si*cur_stride];
      int leftLab=(c>0?s.lab[c-1]:0),upLab=s.lab[c],uprLab=(c+1<N?s.lab[c+1]:0);
      for(int choice=0;choice<3;choice++){
        if(choice==2&&s.xplaced)continue;
        StateInfo t=s;int addsize=0;
        if(choice!=1&&upLab>=1&&upLab<=11){
          bool elsewhere=false;
          for(int i=0;i<N;i++)if(i!=c&&s.lab[i]==upLab)elsewhere=true;
          if(!elsewhere&&(s.flags[upLab]&1)&&((s.flags[upLab]&2)||choice==2))t.haveAN=true;
        }
        if(choice==0){
          t.lab[c]=0;
        }else if(choice==2){
          t.lab[c]=15;t.xplaced=true;
          if(r==0)t.haveAN=true;
          if(r==N-1)t.haveAS=true;
          int neigh[3]={leftLab,upLab,uprLab};
          for(int l:neigh)if(l>=1&&l<=11)t.flags[l]|=2;
        }else{
          addsize=1;
          int neigh[3]={leftLab,upLab,uprLab};
          int newflags=0;if(r==0)newflags|=1;
          for(int l:neigh){
            if(l==15)newflags|=2;
            else if(l>=1&&l<=11)newflags|=s.flags[l];
          }
          int newlab=12;
          for(int l:neigh)if(l>=1&&l<=11){newlab=l;break;}
          for(int i=0;i<N;i++){
            int l=t.lab[i];
            if(l>=1&&l<=11)for(int nl:neigh)if(l==nl){t.lab[i]=newlab;break;}
          }
          t.lab[c]=newlab;
          if(newlab==12){
            bool used[12]={0};
            for(int i=0;i<N;i++)if(t.lab[i]>=1&&t.lab[i]<=11)used[t.lab[i]]=true;
            int ul=1;while(ul<=11&&used[ul])ul++;
            for(int i=0;i<N;i++)if(t.lab[i]==12)t.lab[i]=ul;
            newlab=ul;
          }
          t.flags[newlab]=newflags;
        }
        // flag canonicalization + prune
        {
          bool present[12]={0};
          for(int i=0;i<N;i++)if(t.lab[i]>=1&&t.lab[i]<=11)present[t.lab[i]]=true;
          for(int l=1;l<=11;l++)if(present[l]&&(t.flags[l]&1)&&(t.flags[l]&2)){t.haveAN=true;t.flags[l]&=~2;}
          if(r==N-1){
            bool southcomp[12]={0};
            for(int i=0;i<=c;i++)if(t.lab[i]>=1&&t.lab[i]<=11)southcomp[t.lab[i]]=true;
            for(int l=1;l<=11;l++)if(southcomp[l]&&(t.flags[l]&2)){t.haveAS=true;t.flags[l]&=~2;}
          }
          if(t.haveAN&&t.haveAS)for(int l=1;l<=11;l++)t.flags[l]&=~2;
          bool hasN=false,hasA=false,hasX=false;
          for(int i=0;i<N;i++){
            if(t.lab[i]==15)hasX=true;
            if(t.lab[i]>=1&&t.lab[i]<=11){if(t.flags[t.lab[i]]&1)hasN=true;if(t.flags[t.lab[i]]&2)hasA=true;}
          }
          if(!t.haveAN&&r>0&&!hasN)continue;
          if(!t.haveAS&&t.xplaced&&!hasX&&!hasA)continue;
        }
        canonicalize(t);
        unsigned __int128 key=encode_state(t);
        int didx=dest.get_or_create(key);
        int* dst=&dest.counts[(size_t)didx*next_stride];
        int lim=min(cur_stride,61-addsize);
        for(int a=0;a<lim;a++){
          int v=src[a];if(!v)continue;
          int nv=dst[a+addsize]+v;
          if(nv>=MOD)nv-=MOD;
          dst[a+addsize]=nv;
        }
      }
    }
    };
    DestMap dest;dest.init(cur_keys.size(),next_stride);
    int T=4;
    if((int)cur_keys.size()<20000)T=1;
    if(T==1){
      process_range(0,cur_keys.size(),dest);
    }else{
      vector<DestMap> parts(T);
      vector<thread> th;
      size_t chunk=(cur_keys.size()+T-1)/T;
      for(int t=0;t<T;t++){
        size_t b=t*chunk,e=min(cur_keys.size(),b+chunk);
        parts[t].init(e-b,next_stride);
        th.emplace_back([&,t,b,e](){process_range(b,e,parts[t]);});
      }
      for(auto&tt:th)tt.join();
      for(int t=0;t<T;t++){
        for(size_t i=0;i<parts[t].keys.size();i++){
          int didx=dest.get_or_create(parts[t].keys[i]);
          int* dst=&dest.counts[(size_t)didx*next_stride];
          const int* src=&parts[t].counts[i*next_stride];
          for(int a=0;a<next_stride;a++){
            int v=src[a];if(!v)continue;
            int nv=dst[a]+v;if(nv>=MOD)nv-=MOD;dst[a]=nv;
          }
        }
      }
    }
    cur_keys.swap(dest.keys);
    cur_counts.swap(dest.counts);
    cur_stride=next_stride;
    processed++;
    cerr<<"cell "<<r<<","<<c<<" states="<<cur_keys.size()<<"\n";
  }
  vector<long long>A(N*N+1,0);
  for(size_t si=0;si<cur_keys.size();si++){
    StateInfo s=decode_state(cur_keys[si]);
    if(!s.xplaced)continue;
    bool haveAN=s.haveAN,haveAS=s.haveAS,bad=false,seen[12]={0};
    for(int i=0;i<N;i++){
      int l=s.lab[i];
      if(l>=1&&l<=11&&!seen[l]){
        seen[l]=true;int fl=s.flags[l];
        if(fl&1)bad=true;
        if((fl&2)&&(fl&1))haveAN=true;
        if(fl&2)haveAS=true;
      }
    }
    if(bad||!haveAN||!haveAS)continue;
    const int* src=&cur_counts[si*cur_stride];
    for(int a=0;a<cur_stride;a++){
      int w=a+1;if(w<=N*N)A[w]=(A[w]+src[a])%MOD;
    }
  }
  cerr<<"A_w:";for(int w=1;w<=N*N;w++)if(A[w])cerr<<" w"<<w<<"="<<A[w];cerr<<"\n";
  int M=N*N;
  vector<long long>fact(M+1),invfact(M+1);
  fact[0]=1;for(int i=1;i<=M;i++)fact[i]=fact[i-1]*i%MOD;
  invfact[M]=modpow_ll(fact[M],MOD-2,MOD);
  for(int i=M;i>0;i--)invfact[i-1]=invfact[i]*i%MOD;
  auto C=[&](int n,int k)->long long{if(k<0||k>n)return 0;return fact[n]*invfact[k]%MOD*invfact[n-k]%MOD;};
  long long H=0;
  for(int w=1;w<=M;w++)if(A[w]){
    long long term1=C(M-w,w-1)*fact[w-1]%MOD*fact[w-1]%MOD;
    long long term2=C(M-w,w)*fact[w]%MOD*fact[w-1]%MOD;
    H=(H+A[w]*((term1+term2)%MOD))%MOD;
  }
  cout<<"H("<<N<<")="<<H<<"\n";
  return 0;
}

"""


def _run(exe, n):
    out = subprocess.run(
        [exe, str(n)], check=True, capture_output=True, text=True
    ).stdout
    m = re.search(r"H\(\d+\)=(\d+)", out)
    assert m, out
    return int(m.group(1))


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "solver.cpp")
        exe = os.path.join(tmp, "solver")
        with open(src, "w") as fh:
            fh.write(CPP_SOURCE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-std=c++17", "-pthread", "-o", exe, src],
            check=True,
        )
        assert _run(exe, 2) == 24
        assert _run(exe, 3) == 257760
        assert _run(exe, 4) == 10663950528000 % 1000000007
        return _run(exe, 11)


if __name__ == "__main__":
    print(solve())

"""Expected largest black connected area in a random 7x7 grid.

https://projecteuler.net/problem=701

Colourings are counted exactly by a cell-by-cell plug DP.  The state
is the partition of the seven frontier plugs into connected black
components (canonical labels), the size of each frontier component,
and the largest component already closed off.  Choosing the next
cell white may close the component above it; choosing it black
merges the components above and to the left.  States are encoded in
64-bit keys, transitions are generated for both colours, and equal
states are merged by radix sorting the transition list in a C++
helper.  The exact sum of maximum component sizes over all 2^49
colourings is divided by 2^49 and rounded to 8 decimal places.

Answer: 13.51099836
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <bits/stdc++.h>
using namespace std;
struct Entry{uint64_t key; long long cnt;};
int main(int argc,char**argv){
 int W=atoi(argv[1]); int H=atoi(argv[2]);
 vector<Entry> cur,nxt,tmp;
 cur.push_back({0,1});
 vector<int> count(65536);
 for(int cell=0;cell<W*H;cell++){
   int c=cell%W;
   nxt.clear(); nxt.reserve(cur.size()*2);
   for(auto &e:cur){
     uint64_t t=e.key; int sz[4]={0};int lab[7]={0};
     for(int i=3;i>=0;i--){sz[i]=(int)(t&63);t>>=6;}
     for(int i=W-1;i>=0;i--){lab[i]=(int)(t&7);t>>=3;}
     int mx=(int)t; int top=lab[c]; int left=c>0?lab[c-1]:0;
     for(int black=0;black<=1;black++){
       int nlab[7]={0};int nsz_raw[8]={0};int nmx=mx;
       for(int i=0;i<W;i++)nlab[i]=lab[i];
       if(!black){
         nlab[c]=0;
         if(top>0){bool elsewhere=false;for(int i=0;i<W;i++)if(nlab[i]==top)elsewhere=true;if(!elsewhere)nmx=max(nmx,sz[top-1]);}
         for(int l=1;l<=4;l++)nsz_raw[l]=sz[l-1];
       }else{
         int merged=1+(top?sz[top-1]:0)+((left&&left!=top)?sz[left-1]:0);
         for(int i=0;i<W;i++)if((top&&nlab[i]==top)||(left&&nlab[i]==left))nlab[i]=7;
         nlab[c]=7;
         for(int l=1;l<=4;l++)nsz_raw[l]=sz[l-1];
         nsz_raw[7]=merged;
       }
       int maplab[8]={0};int clab[7]={0};int csz[4]={0};int nk=0;
       for(int i=0;i<W;i++)if(nlab[i]){int old=nlab[i];if(!maplab[old]){maplab[old]=++nk;csz[nk-1]=nsz_raw[old];}clab[i]=maplab[old];}
       uint64_t nkey=nmx;
       for(int i=0;i<W;i++)nkey=(nkey<<3)|clab[i];
       for(int i=0;i<4;i++)nkey=(nkey<<6)|csz[i];
       nxt.push_back({nkey,e.cnt});
     }
   }
   tmp.resize(nxt.size());
   // radix sort nxt by key, 4 passes of 16 bits
   vector<Entry> *src=&nxt,*dst=&tmp;
   for(int pass=0;pass<4;pass++){
     fill(count.begin(),count.end(),0);
     int shift=pass*16;
     for(auto &e:*src)count[(e.key>>shift)&65535]++;
     int sum=0; for(int i=0;i<65536;i++){int cc=count[i];count[i]=sum;sum+=cc;}
     for(auto &e:*src)(*dst)[count[(e.key>>shift)&65535]++]=e;
     swap(src,dst);
   }
   // after 4 passes sorted data is back in nxt
   cur.clear();
   for(auto &e:nxt){
     if(!cur.empty() && cur.back().key==e.key)cur.back().cnt+=e.cnt;
     else cur.push_back(e);
   }
 }
 __int128 total=0;
 for(auto &e:cur){
   uint64_t t=e.key;int sz[4]={0};
   for(int i=3;i>=0;i--){sz[i]=(int)(t&63);t>>=6;}
   for(int i=W-1;i>=0;i--)t>>=3;
   int mx=(int)t;for(int i=0;i<4;i++)mx=max(mx,sz[i]);
   total+=(__int128)e.cnt*mx;
 }
 long long tot=(long long)total;cout<<tot<<"\n";
 cout.setf(ios::fixed);cout<<setprecision(12)<<(double)((long double)tot/(long double)(1LL<<(W*H)))<<"\n";
 return 0;
}
"""


def _run(args):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.cpp")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["g++", "-O3", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run([exe] + [str(a) for a in args],
                             capture_output=True, text=True, check=True)
    return out.stdout.strip()


def _expected(w, h):
    out = _run([w, h]).splitlines()
    total = int(out[0])
    from decimal import Decimal, getcontext
    getcontext().prec = 30
    return Decimal(total) / Decimal(1 << (w * h))


def solve():
    assert abs(float(_expected(2, 2)) - 1.875) < 1e-12
    assert abs(float(_expected(4, 4)) - 5.76487732) < 5e-9
    value = _expected(7, 7)
    return f"{value:.8f}"


if __name__ == "__main__":
    print(solve())

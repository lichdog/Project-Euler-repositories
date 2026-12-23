"""Problem 987: Number of ways to choose eight disjoint straights from a 52-card deck, order irrelevant.
Approach: Rank-by-rank DP (embedded C++): active straights are tracked by their ending rank and whether they are still monochromatic, suits are assigned injectively at each rank, and the ace-low straight is carried dormant between ranks 5 and ace. The DP is checked against the given counts for one and two straights.
Answer: 11044580082199135512
Link: https://projecteuler.net/problem=987
"""
import subprocess
import tempfile
from pathlib import Path

CPP_SOURCE = r'''
#include <bits/stdc++.h>
using namespace std;
using i128=unsigned __int128;
string tostr(i128 x){ if(!x) return "0"; string s; while(x){s.push_back(char(48+x%10)); x/=10;} reverse(s.begin(),s.end()); return s;}
// item encode byte: end(4 bits) | mono+2 (3 bits:0=-2,1=-1,2..5 suit0..3) | kind<<7
// state key: pos(4) started(4) count(4) items sorted bytes up to 8 -> use string key in unordered_map with custom __int128? items 8 bytes + pos/started in separate recursion memo unordered_map<uint64_t,long long> where key packs items bytes sorted (0 padding) and pos/started in high bits beyond 64? Use map of tuple via unordered_map<string,i128>
int T;
unordered_map<string,i128> memo;
i128 dfs(int pos, vector<unsigned char> items, int started){
    if(pos==15){
        return (started==T && items.empty())?1:0;
    }
    sort(items.begin(), items.end());
    string key; key.push_back(char(pos)); key.push_back(char(started));
    for(auto c:items) key.push_back(char(c));
    auto it=memo.find(key); if(it!=memo.end()) return it->second;
    vector<unsigned char> covering, dormant;
    for(auto c:items){
        int kind=c>>7;
        if(kind==0 || pos<=5 || pos==14) covering.push_back(c); else dormant.push_back(c);
    }
    i128 total=0;
    if((int)covering.size()<=4){
        int max_new = (pos>=2 && pos<=10) ? min(4-(int)covering.size(), T-started) : 0;
        // iterate k, new suit mask, assignment of distinct suits to covering (permutation; combinations if pos==2)
        for(int k=0;k<=max_new;k++){
            for(int mask=0;mask<16;mask++) if(__builtin_popcount(mask)==k){
                vector<int> rem;
                for(int s=0;s<4;s++) if(!(mask>>s&1)) rem.push_back(s);
                // assignments: choose ordered tuple distinct from rem length covering.size()
                vector<int> assign(covering.size());
                function<void(int,int)> gen=[&](int idx,int used){
                    if(idx==(int)covering.size()){
                        vector<unsigned char> nxt=dormant;
                        bool ok=true;
                        for(size_t i=0;i<covering.size();i++){
                            int c=covering[i]; int end=c&15; int mono=((c>>4)&7)-2; int kind=c>>7; int s=assign[i];
                            int nmono = (mono==-2||mono==s)?s:-1;
                            if(end==pos){ if(nmono!=-1){ok=false;break;} }
                            else nxt.push_back((unsigned char)(end | ((nmono+2)<<4) | (kind<<7)));
                        }
                        if(!ok) return;
                        for(int s=0;s<4;s++) if(mask>>s&1){
                            nxt.push_back((unsigned char)((pos+4) | ((s+2)<<4)));
                        }
                        total += dfs(pos+1,nxt,started+k);
                        return;
                    }
                    for(int s:rem) if(!(used>>s&1)){
                        if(pos==2 && idx>0 && s<assign[idx-1]) continue; // combinations increasing
                        assign[idx]=s; gen(idx+1,used|(1<<s));
                    }
                };
                gen(0,0);
            }
        }
    }
    memo[key]=total;
    return total;
}
int main(int argc,char**argv){
    for(int t:{1,2,8}){
        T=t; memo.clear(); i128 tot=0;
        for(int a0=0;a0<=min(4,t);a0++){
            vector<unsigned char> items;
            for(int i=0;i<a0;i++) items.push_back((unsigned char)(14 | (0<<4) | (1<<7))); // mono -2
            tot += dfs(2,items,a0);
        }
        cout<<t<<" "<<tostr(tot)<<" states "<<memo.size()<<"\n";
    }
}
'''

def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "p987.cpp"
        exe = Path(tmp) / "p987"
        src.write_text(CPP_SOURCE)
        subprocess.run(["g++", "-O2", "-std=c++17", str(src), "-o", str(exe)],
                       check=True, capture_output=True, text=True)
        out = subprocess.run([str(exe)], check=True, capture_output=True, text=True).stdout
    counts = {}
    for line in out.splitlines():
        t, value, *_ = line.split()
        counts[int(t)] = int(value)
    assert counts[1] == 10200
    assert counts[2] == 31832952
    return counts[8]

if __name__ == "__main__":
    print(solve())

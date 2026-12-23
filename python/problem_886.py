"""Count coprime permutations of 2..34 modulo 83456729.

https://projecteuler.net/problem=886

Approach: there are 17 even and 16 odd numbers, and no two evens
can be adjacent (they share the factor 2), so evens and odds
must alternate, starting and ending with an even.  An even-odd
adjacent pair is coprime iff they share no odd prime factor.
Group evens and odds by their set of odd prime factors (a mask
over the primes 3,5,7,11,13,17): evens have types
(mask,count) = (0,5),({3},4),({5},2),({7},2),({11},1),
({13},1),({3,5},1),({17},1), and odds have types
({3},3),({5},2),({7},1),({11},1),({13},1),({17},1),(0,4),
({3,5},1),({3,7},1),({3,11},1).  DP over the numbers of each
type used so far and the mask of the last placed number,
multiplying by the number of remaining choices of the chosen
type, counts the alternating sequences with disjoint adjacent
masks.  The DP has at most about 7*10^5 states per step and is
run in a small embedded C helper.  Checks: P(4)=2 and
P(10)=576 by an independent subset DP in Python.

Answer: 5570163
"""
import math
import os
import subprocess
import tempfile

C_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
const int MOD=83456729;
struct Type{int mask,cnt;};
struct State{uint16_t ec,oc; int val[10];};
int main(){
 vector<Type> E={{0,5},{1,4},{2,2},{4,2},{8,1},{16,1},{3,1},{32,1}};
 vector<Type> O={{1,3},{2,2},{4,1},{8,1},{16,1},{32,1},{0,4},{3,1},{5,1},{9,1}};
 auto strides=[&](vector<Type>&T){vector<int>s;int p=1;
   for(auto&t:T){s.push_back(p);p*=t.cnt+1;}return s;};
 auto es=strides(E), os=strides(O);
 int EC=4320, OC=7680;
 vector<array<unsigned char,8>> eused(EC);
 for(int ec=0;ec<EC;ec++)
   for(int i=0;i<8;i++) eused[ec][i]=(ec/es[i])%(E[i].cnt+1);
 vector<array<unsigned char,10>> oused(OC);
 for(int oc=0;oc<OC;oc++)
   for(int i=0;i<10;i++) oused[oc][i]=(oc/os[i])%(O[i].cnt+1);
 vector<int> idx((size_t)EC*OC,-1);
 vector<State> dp, nd;
 State init{}; init.ec=0; init.oc=0;
 memset(init.val,0,sizeof(init.val)); init.val[0]=1; dp.push_back(init);
 for(int step=0;step<33;step++){
   nd.clear(); nd.reserve(dp.size()*2);
   bool nextEven=(step%2==0);
   for(auto &st:dp){
     if(nextEven){
       long long total=0,P[6]={0},pair01=0;
       if(step==0){ total=st.val[0]; }
       else{
         for(int j=0;j<10;j++){int v=st.val[j]; if(!v)continue;
           total+=v; int m=O[j].mask;
           for(int b=0;b<6;b++) if(m>>b&1)P[b]+=v;
           if((m&3)==3)pair01+=v;}
       }
       for(int i=0;i<8;i++){
         int used=eused[st.ec][i]; if(used>=E[i].cnt) continue;
         long long sum; int m=E[i].mask;
         if(step==0||m==0) sum=total;
         else if(m==3) sum=total-P[0]-P[1]+pair01;
         else sum=total-P[__builtin_ctz(m)];
         if(!sum) continue;
         int nec=st.ec+es[i]; size_t id=(size_t)nec*OC+st.oc;
         int pos=idx[id];
         if(pos<0){pos=nd.size();idx[id]=pos;State ns{};
           ns.ec=nec;ns.oc=st.oc;memset(ns.val,0,sizeof(ns.val));
           nd.push_back(ns);}
         nd[pos].val[i]=(nd[pos].val[i]+(sum%MOD)*(E[i].cnt-used))%MOD;
       }
     }else{
       long long total=0,P[6]={0},pair01=0;
       for(int j=0;j<8;j++){int v=st.val[j]; if(!v)continue;
         total+=v; int m=E[j].mask;
         for(int b=0;b<6;b++) if(m>>b&1)P[b]+=v;
         if((m&3)==3)pair01+=v;}
       for(int i=0;i<10;i++){
         int used=oused[st.oc][i]; if(used>=O[i].cnt) continue;
         long long sum; int m=O[i].mask;
         if(m==0) sum=total;
         else if(m==3) sum=total-P[0]-P[1]+pair01;
         else if(m==5) sum=total-P[0]-P[2];
         else if(m==9) sum=total-P[0]-P[3];
         else sum=total-P[__builtin_ctz(m)];
         if(!sum) continue;
         int noc=st.oc+os[i]; size_t id=(size_t)st.ec*OC+noc;
         int pos=idx[id];
         if(pos<0){pos=nd.size();idx[id]=pos;State ns{};
           ns.ec=st.ec;ns.oc=noc;memset(ns.val,0,sizeof(ns.val));
           nd.push_back(ns);}
         nd[pos].val[i]=(nd[pos].val[i]+(sum%MOD)*(O[i].cnt-used))%MOD;
       }
     }
   }
   dp.swap(nd);
 }
 long long ans=0;
 for(auto&st:dp)for(int j=0;j<8;j++)ans+=st.val[j];
 printf("%lld\n",ans%MOD);
 return 0;
}
"""


def P_small(n):
    nums = list(range(2, n + 1))
    m = len(nums)
    dp = [[0] * m for _ in range(1 << m)]
    for i in range(m):
        dp[1 << i][i] = 1
    for mask in range(1 << m):
        for last in range(m):
            val = dp[mask][last]
            if not val:
                continue
            for nxt in range(m):
                if not mask >> nxt & 1 and math.gcd(nums[last], nums[nxt]) == 1:
                    dp[mask | 1 << nxt][nxt] += val
    return sum(dp[-1])


def solve():
    assert P_small(4) == 2
    assert P_small(10) == 576
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.cpp")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-o", exe, src],
            check=True, capture_output=True, timeout=300,
        )
        out = subprocess.run(
            [exe], check=True, capture_output=True, text=True, timeout=3600
        )
        return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

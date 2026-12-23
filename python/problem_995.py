"""
Project Euler Problem 995: A Particular Pair of Polynomials
https://projecteuler.net/problem=995

Summary:
    For prime p, S(p) is the least s such that
    1+x+...+x^(p-1) divides 1+sum_{d|s} x^d.  Find the product of
    S(p) over primes p<20000 in scientific notation.

Approach:
    For odd p put N=p-1.  Evaluating at a primitive p-th root of unity
    shows divisibility holds iff s has exactly N divisors, p does not
    divide s, and the divisors of s are pairwise distinct modulo p
    (their residues must be all of F_p^*).  Write s=prod q_i^(e_i) with
    distinct primes q_i and prod(e_i+1)=N.  With a_i the discrete log
    of q_i modulo p, the divisor residues are distinct iff the sums
    sum f_i a_i (0<=f_i<=e_i) tile Z_N.  By Fourier analysis on Z_N
    this tiling holds iff for every divisor d>1 of N some slot i has
    d/gcd(d,a_i) dividing e_i+1 and greater than 1.

    Only the valuations alpha_{i,l}=v_l(a_i) for primes l|N matter.
    Writing E_l=v_l(N), u_{i,l}=v_l(e_i+1) and delta_l=v_l(d), slot i
    "covers" delta iff delta<=alpha_i+u_i componentwise but not
    delta<=alpha_i.  We need every nonzero delta in the box
    prod[0,E_l] covered.  A prime q!=p has a type alpha(q), computed
    from a discrete-log table modulo p; for a fixed type only its
    smallest primes can be optimal (the t-th slot using that type, in
    decreasing e order, gets its t-th smallest prime).

    For each multiplicative partition prod(e_i+1)=N (a "pattern") we
    minimise sum e_i log q_i over type assignments by exact
    branch-and-bound.  An incumbent comes from the prefix
    construction: ordering the slots and giving slot i the type
    alpha=sum_{t<i} u_t always covers every nonzero delta (take the
    first prefix reaching delta), using the smallest prime of each
    type.  The incumbent bounds every prime that could appear in a
    better solution, so the candidate pool (smallest primes of each
    type up to that bound, at most Omega(N) per type) is complete.
    The search branches on an uncovered delta with fewest options
    (slot,type) covering it; identical slots are taken in order, the
    incremental cost of reusing a type inserts e into that type's
    sorted exponent list, and remaining slots are lower-bounded by
    matching their exponents to the smallest unused primes.  Once all
    deltas are covered, remaining slots optimally take the smallest
    unused primes.  This proves optimality for every p<20000; the
    returned assignments are re-verified in Python below, together
    with the given T(20) and T(100) checks.

Answer:
    2.21322e536280

Link:
    https://projecteuler.net/problem=995
"""

import itertools
import math
import os
import re
import subprocess
import tempfile
from decimal import Decimal, getcontext

CPP_SOURCE = r"""
#include <bits/stdc++.h>
using namespace std;
using Mask = array<unsigned long long,3>;
Mask maskOr(const Mask&a,const Mask&b){return {a[0]|b[0],a[1]|b[1],a[2]|b[2]};}
bool maskSubset(const Mask&a,const Mask&b){
  return (a[0]&~b[0])==0 && (a[1]&~b[1])==0 && (a[2]&~b[2])==0;
}
long long modpow_ll(long long a,long long e,long long mod){long long r=1%mod;a%=mod;while(e){if(e&1)r=r*a%mod;a=a*a%mod;e>>=1;}return r;}
vector<int> PRIMES;
struct Solver{
  int p,N,r,D,K;
  vector<int> ls,Es,strides,delta_m,smallest_prime,type_of_residue;
  vector<vector<int>> deltas,pool_primes;
  vector<vector<Mask>> cover;
  Mask fullMask, nonzeroMask;
  double incumbent=1e100;
  vector<int> best_pat,best_assign;
  long long nodes=0;
  int max_pool_prime=0;
  long long pool_scan_limit=0;
  bool pool_complete=false;
  int encode(const vector<int>&v){int c=0;for(int j=0;j<r;j++)c+=v[j]*strides[j];return c;}
  Solver(int p_):p(p_){
    N=p-1; int n=N;
    for(int d=2;d*d<=n;d++) if(n%d==0){int c=0;while(n%d==0){n/=d;c++;}ls.push_back(d);Es.push_back(c);}
    if(n>1){ls.push_back(n);Es.push_back(1);}
    r=ls.size(); K=0; for(int e:Es)K+=e;
    strides.assign(r,1);
    for(int j=1;j<r;j++)strides[j]=strides[j-1]*(Es[j-1]+1);
    D=strides[r-1]*(Es[r-1]+1);
    deltas.assign(D,vector<int>(r)); delta_m.assign(D,1);
    for(int idx=0;idx<D;idx++){int t=idx;for(int j=0;j<r;j++){int v=t%(Es[j]+1);t/=(Es[j]+1);deltas[idx][j]=v;for(int e=0;e<v;e++)delta_m[idx]*=ls[j];}}
    fullMask={0,0,0};
    for(int i=0;i<D;i++)fullMask[i/64]|=1ULL<<(i%64);
    nonzeroMask=fullMask; nonzeroMask[0]&=~1ULL;
    int g=2;
    while(true){bool ok=true;for(int l:ls)if(modpow_ll(g,N/l,p)==1){ok=false;break;}if(ok)break;g++;}
    type_of_residue.assign(p,-1);
    long long cur=1;
    for(int a=0;a<N;a++){
      int ai;
      if(a==0)ai=encode(Es);
      else{vector<int> alpha(r);for(int j=0;j<r;j++){int t=a,c=0;while(t%ls[j]==0){t/=ls[j];c++;}alpha[j]=min(c,Es[j]);}ai=encode(alpha);}
      type_of_residue[cur]=ai; cur=cur*g%p;
    }
    cover.assign(D,vector<Mask>(D));
    for(int ai=0;ai<D;ai++)for(int ui=0;ui<D;ui++){
      Mask m={0,0,0};
      for(int di=0;di<D;di++){
        bool le1=true,le2=true;
        for(int j=0;j<r;j++){
          if(deltas[di][j]>deltas[ai][j]+deltas[ui][j])le1=false;
          if(deltas[di][j]>deltas[ai][j])le2=false;
        }
        if(le1&&!le2)m[di/64]|=1ULL<<(di%64);
      }
      cover[ai][ui]=m;
    }
    smallest_prime.assign(D,-1); int found=0;
    for(int q:PRIMES){
      if(q==p)continue;
      int t=type_of_residue[q%p];
      if(t>=0&&smallest_prime[t]==-1){smallest_prime[t]=q;if(++found==D)break;}
    }
    if(found<D)throw runtime_error("smallest prime per type not found");
  }
  vector<int> uvec_of_m(int m){vector<int>u(r,0);for(int j=0;j<r;j++)while(m%ls[j]==0){m/=ls[j];u[j]++;}return u;}
  vector<vector<int>> patterns(){
    vector<vector<int>>res;vector<int>cur;
    function<void(int,int)>rec=[&](int rem,int maxf){
      if(rem==1){res.push_back(cur);return;}
      for(int d=min(rem,maxf);d>=2;d--)if(rem%d==0){cur.push_back(d);rec(rem/d,d);cur.pop_back();}
    };
    rec(N,N);return res;
  }
  double prefix_cost(const vector<int>&pat,vector<int>*out){
    vector<int>pref(r,0),assign;double cost=0;
    for(int m:pat){
      int q=smallest_prime[encode(pref)];
      if(q<0)return 1e100;
      cost+=(m-1)*log((double)q);assign.push_back(q);
      auto u=uvec_of_m(m);for(int j=0;j<r;j++)pref[j]+=u[j];
    }
    if(out)*out=assign;
    return cost;
  }
  double pat_lb(const vector<int>&pat){
    vector<int>es;for(int m:pat)es.push_back(m-1);
    sort(es.begin(),es.end(),greater<int>());
    double s=0;int idx=0;
    for(int q:PRIMES){if(q==p)continue;s+=es[idx]*log((double)q);if(++idx==(int)es.size())break;}
    return s;
  }
  double lb_other(const vector<int>&pat,int skip_e){
    vector<int>es;bool skipped=false;
    for(int m:pat){int e=m-1;if(e==skip_e&&!skipped){skipped=true;continue;}es.push_back(e);}
    sort(es.begin(),es.end(),greater<int>());
    double s=0;int idx=0;
    for(int q:PRIMES){if(q==p)continue;if(idx>=(int)es.size())break;s+=es[idx]*log((double)q);idx++;}
    return s;
  }
  void build_pool(double qcap){
    pool_primes.assign(D,{});int complete=0;
    for(int q:PRIMES){
      if(q>qcap)break;
      if(q==p)continue;
      int t=type_of_residue[q%p];
      if((int)pool_primes[t].size()<K){
        pool_primes[t].push_back(q);max_pool_prime=max(max_pool_prime,q);
        if((int)pool_primes[t].size()==K)complete++;
      }
      if(complete>=D)break;
    }
    pool_complete=(complete>=D);
    pool_scan_limit=(long long)min(qcap,(double)INT_MAX);
  }
  void bnb_pattern(const vector<int>&pat_in){
    vector<int>slots=pat_in;sort(slots.begin(),slots.end(),greater<int>());
    int k=slots.size();vector<int>es(k),uidx(k);
    for(int i=0;i<k;i++){es[i]=slots[i]-1;uidx[i]=encode(uvec_of_m(slots[i]));}
    vector<Mask>suf(k+1,Mask{0,0,0});
    for(int i=k-1;i>=0;i--){Mask opt={0,0,0};for(int ai=0;ai<D;ai++)opt=maskOr(opt,cover[ai][uidx[i]]);suf[i]=maskOr(suf[i+1],opt);}
    vector<vector<int>>suf_u(k+1,vector<int>(r,0));
    for(int i=k-1;i>=0;i--){suf_u[i]=suf_u[i+1];auto u=uvec_of_m(slots[i]);for(int j=0;j<r;j++)suf_u[i][j]+=u[j];}
    vector<int>occ(D,0),assign(k,-1),assign_type(k,-1);
    function<void(int,double,Mask)>rec=[&](int i,double cost,Mask covered){
      nodes++;
      if(cost>=incumbent-1e-12)return;
      if(!maskSubset(nonzeroMask,maskOr(covered,suf[i])))return;
      if(maskSubset(nonzeroMask,covered)){
        double total=cost;vector<int>rem;int idx=i;
        for(int q:PRIMES){
          if(idx>=k)break;if(q==p)continue;
          bool used=false;for(int t=0;t<i;t++)if(assign[t]==q)used=true;
          if(used)continue;
          total+=es[idx]*log((double)q);rem.push_back(q);idx++;
          if(total>=incumbent-1e-12)return;
        }
        if(idx<k)return;
        if(total<incumbent-1e-12){incumbent=total;best_pat=slots;best_assign=assign;for(int t=0;t<(int)rem.size();t++)best_assign[i+t]=rem[t];}
        return;
      }
      if(i>=k)return;
      {
        double lb=0;int idx=i;
        for(int q:PRIMES){
          if(idx>=k)break;if(q==p)continue;
          bool used=false;for(int t=0;t<i;t++)if(assign[t]==q)used=true;
          if(used)continue;
          lb+=es[idx]*log((double)q);idx++;
        }
        if(cost+lb>=incumbent-1e-12)return;
      }
      if(i==k-1){
        Mask need={nonzeroMask[0]&~covered[0],nonzeroMask[1]&~covered[1],nonzeroMask[2]&~covered[2]};
        int bestq=INT_MAX,bestt=-1;
        for(int ai=0;ai<D;ai++){
          if(i>0&&slots[i]==slots[i-1]&&ai<assign_type[i-1])continue;
          if(!maskSubset(need,cover[ai][uidx[i]]))continue;
          if(occ[ai]>=(int)pool_primes[ai].size())continue;
          int q=pool_primes[ai][occ[ai]];
          if(q<bestq){bestq=q;bestt=ai;}
        }
        if(bestt>=0){
          double total=cost+es[i]*log((double)bestq);
          if(total<incumbent-1e-12){incumbent=total;best_pat=slots;best_assign=assign;best_assign[i]=bestq;}
        }
        return;
      }
      vector<int>alo(r,0),ahi(r,1000000);
      auto ui_vec=uvec_of_m(slots[i]);
      // prime-power delta waste filter data
      vector<int> tmask(r,0), slack(r,0);
      for(int j=0;j<r;j++){
        int cnt=0;
        for(int t=1;t<=Es[j];t++){
          vector<int>delta(r,0);delta[j]=t;int di=encode(delta);
          bool cov=(covered[di/64]>>(di%64))&1ULL;
          if(!cov){tmask[j]|=1<<(t-1);cnt++;}
        }
        slack[j]=suf_u[i][j]-cnt;
        if(slack[j]<0)return;
      }
      for(int j=0;j<r;j++)if(ui_vec[j]>0&&suf_u[i+1][j]==0){
        for(int t=1;t<=Es[j];t++){
          vector<int>delta(r,0);delta[j]=t;int di=encode(delta);
          bool cov=(covered[di/64]>>(di%64))&1ULL;
          if(!cov){alo[j]=max(alo[j],t-ui_vec[j]);ahi[j]=min(ahi[j],t-1);}
        }
      }
      struct Cand{int ai,q;double c;};
      vector<Cand>cands;cands.reserve(D);
      for(int ai=0;ai<D;ai++){
        if(i>0&&slots[i]==slots[i-1]&&ai<assign_type[i-1])continue;
        bool ok=true;
        for(int j=0;j<r;j++)if(deltas[ai][j]<alo[j]||deltas[ai][j]>ahi[j]){ok=false;break;}
        if(ok)for(int j=0;j<r;j++)if(ui_vec[j]>0){
          int a=deltas[ai][j],waste=0;
          for(int t=a+1;t<=a+ui_vec[j];t++)if(t>Es[j]||!(tmask[j]&(1<<(t-1))))waste++;
          if(waste>slack[j]){ok=false;break;}
        }
        if(!ok)continue;
        if(occ[ai]>=(int)pool_primes[ai].size())continue;
        int q=pool_primes[ai][occ[ai]];
        double c=cost+es[i]*log((double)q);
        if(c>=incumbent-1e-12)continue;
        cands.push_back({ai,q,c});
      }
      sort(cands.begin(),cands.end(),[](const Cand&a,const Cand&b){return a.q<b.q;});
      for(auto cand:cands){
        occ[cand.ai]++;assign[i]=cand.q;assign_type[i]=cand.ai;
        rec(i+1,cand.c,maskOr(covered,cover[cand.ai][uidx[i]]));
        occ[cand.ai]--;assign[i]=-1;assign_type[i]=-1;
      }
    };
    rec(0,0.0,Mask{0,0,0});
  }

  void bnb_pattern2(const vector<int>&pat_in){
    vector<int>slots=pat_in;sort(slots.begin(),slots.end(),greater<int>());
    int k=slots.size();vector<int>es(k),uidx(k);
    for(int i=0;i<k;i++){es[i]=slots[i]-1;uidx[i]=encode(uvec_of_m(slots[i]));}
    // coverers per distinct uidx: [uidx][delta] -> list alpha
    map<int,vector<vector<int>>> coverers;
    for(int i=0;i<k;i++)if(!coverers.count(uidx[i])){
      vector<vector<int>> bydelta(D);
      for(int ai=0;ai<D;ai++){
        Mask cm=cover[ai][uidx[i]];
        for(int d=0;d<D;d++)if((cm[d/64]>>(d%64))&1ULL)bydelta[d].push_back(ai);
      }
      coverers[uidx[i]]=move(bydelta);
    }
    vector<int> assign_type(k,-1);
    vector<vector<int>> type_es(D);
    vector<double> type_contrib(D,0.0);
    unordered_set<int> used_primes;
    used_primes.reserve(64);
    function<double(int)> lb_remaining=[&](int assigned_mask)->double{
      // remaining es descending (slots already desc)
      double lb=0;int idx=0;
      vector<int> rem;
      for(int i=0;i<k;i++)if(!(assigned_mask>>i&1))rem.push_back(es[i]);
      if(rem.empty())return 0;
      for(int q:PRIMES){
        if(q==p)continue;
        if(used_primes.count(q))continue;
        lb+=rem[idx]*log((double)q);idx++;
        if(idx==(int)rem.size())break;
      }
      return lb;
    };
    function<void(int,double,Mask)> rec=[&](int assigned_mask,double cost,Mask covered){
      nodes++;
      if(cost>=incumbent-1e-12)return;
      if(maskSubset(nonzeroMask,covered)){
        double total=cost+lb_remaining(assigned_mask);
        if(total<incumbent-1e-12){
          // reconstruct assignment
          vector<int> assign(k,-1);
          // assigned slots by type
          map<int,vector<int>> bytype;
          for(int i=0;i<k;i++)if(assigned_mask>>i&1)bytype[assign_type[i]].push_back(i);
          for(auto&kv:bytype){
            auto &v=kv.second;
            sort(v.begin(),v.end(),[&](int a,int b){return es[a]>es[b];});
            for(size_t t=0;t<v.size();t++)assign[v[t]]=pool_primes[kv.first][t];
          }
          int idx=0;vector<int> rem_slots;
          for(int i=0;i<k;i++)if(!(assigned_mask>>i&1))rem_slots.push_back(i);
          for(int q:PRIMES){
            if(idx>=(int)rem_slots.size())break;
            if(q==p||used_primes.count(q))continue;
            assign[rem_slots[idx++]]=q;
          }
          incumbent=total;best_pat=slots;best_assign=assign;
        }
        return;
      }
      if(assigned_mask==(1<<k)-1)return;
      if(cost+lb_remaining(assigned_mask)>=incumbent-1e-12)return;
      // choose uncovered delta with fewest options
      struct Opt{int slot,ai;double dcost;};
      vector<Opt> best_opts;
      bool first=true;
      // distinct slot representatives: first unassigned of each identical group
      vector<int> reps;
      for(int i=0;i<k;i++)if(!(assigned_mask>>i&1)){
        if(i>0&&slots[i]==slots[i-1]&&!(assigned_mask>>(i-1)&1))continue;
        reps.push_back(i);
      }
      for(int d=1;d<D;d++){
        if((covered[d/64]>>(d%64))&1ULL)continue;
        vector<Opt> opts;
        for(int i:reps){
          for(int ai:coverers[uidx[i]][d]){
            int occ=(int)type_es[ai].size();
            if(occ>=(int)pool_primes[ai].size())continue;
            // incremental cost of adding es[i] to type ai
            vector<int> nes=type_es[ai];nes.push_back(es[i]);sort(nes.begin(),nes.end(),greater<int>());
            double nc=0;
            for(size_t t=0;t<nes.size();t++)nc+=nes[t]*log((double)pool_primes[ai][t]);
            double dcost=nc-type_contrib[ai];
            if(cost+dcost>=incumbent-1e-12)continue;
            opts.push_back({i,ai,dcost});
          }
        }
        if(opts.empty())return;
        if(first||opts.size()<best_opts.size()){
          best_opts=move(opts);first=false;
          if(best_opts.size()==1)break;
        }
      }
      sort(best_opts.begin(),best_opts.end(),[](const Opt&a,const Opt&b){return a.dcost<b.dcost;});
      for(auto opt:best_opts){
        int i=opt.slot,ai=opt.ai;
        int occ_before=(int)type_es[ai].size();
        int new_prime=pool_primes[ai][occ_before];
        // apply
        vector<int> old_es=type_es[ai];double old_contrib=type_contrib[ai];
        type_es[ai].push_back(es[i]);sort(type_es[ai].begin(),type_es[ai].end(),greater<int>());
        double nc=0;for(size_t t=0;t<type_es[ai].size();t++)nc+=type_es[ai][t]*log((double)pool_primes[ai][t]);
        type_contrib[ai]=nc;
        assign_type[i]=ai;used_primes.insert(new_prime);
        rec(assigned_mask|(1<<i),cost+opt.dcost,maskOr(covered,cover[ai][uidx[i]]));
        used_primes.erase(new_prime);assign_type[i]=-1;
        type_es[ai]=old_es;type_contrib[ai]=old_contrib;
      }
    };
    rec(0,0.0,Mask{0,0,0});
  }
  double solve(){
    auto pats=patterns();
    mt19937 rng(12345+p);
    for(auto&pat:pats){
      vector<vector<int>>perms;
      if(pat.size()<=7){
        auto pp=pat;sort(pp.begin(),pp.end());
        do{perms.push_back(pp);}while(next_permutation(pp.begin(),pp.end()));
      }else{
        auto pp=pat;sort(pp.begin(),pp.end(),greater<int>());perms.push_back(pp);
        sort(pp.begin(),pp.end());perms.push_back(pp);
        for(int t=0;t<200;t++){shuffle(pp.begin(),pp.end(),rng);perms.push_back(pp);}
      }
      for(auto&perm:perms){
        vector<int>assign;double c=prefix_cost(perm,&assign);
        if(c<incumbent){incumbent=c;best_pat=perm;best_assign=assign;}
      }
    }
    double qcap=0;
    for(auto&pat:pats){
      if(pat_lb(pat)>=incumbent-1e-12)continue;
      set<int>eset;for(int m:pat)eset.insert(m-1);
      for(int e:eset)qcap=max(qcap,exp((incumbent-lb_other(pat,e))/e));
    }
    bool qcap_capped=qcap>20000000.0;
    qcap=min(qcap,20000000.0);
    build_pool(qcap);
    if(qcap_capped&&!pool_complete)throw runtime_error("pool incomplete at cap");
    vector<pair<double,vector<int>>>pp;
    for(auto&pat:pats)pp.push_back({pat_lb(pat),pat});
    sort(pp.begin(),pp.end(),[](auto&a,auto&b){return a.first<b.first;});
    for(auto&pr:pp){
      if(pr.first>=incumbent-1e-12)continue;
      bnb_pattern2(pr.second);
    }
    return incumbent;
  }
};
int main(int argc,char**argv){
  int LIM=20000000;
  vector<char>comp(LIM+1,0);
  for(int i=2;i<=LIM;i++)if(!comp[i]){PRIMES.push_back(i);if((long long)i*i<=LIM)for(long long j=1LL*i;j<=LIM;j+=i)comp[j]=1;}
  int lo=argc>1?atoi(argv[1]):3,hi=argc>2?atoi(argv[2]):100,nthreads=argc>3?atoi(argv[3]):4;
  vector<int>ps;for(int q:PRIMES)if(q>=lo&&q<hi)ps.push_back(q);
  vector<double>logs(ps.size(),0),times(ps.size(),0);
  vector<long long>nodesv(ps.size(),0);
  vector<string>infos(ps.size());
  atomic<size_t>nextidx(0);
  auto worker=[&](){
    while(true){
      size_t idx=nextidx.fetch_add(1);if(idx>=ps.size())break;
      int p=ps[idx];if(p==2){infos[idx]="1";continue;}
      auto t0=chrono::steady_clock::now();
      Solver s(p);double best=s.solve();
      auto t1=chrono::steady_clock::now();
      logs[idx]=best;nodesv[idx]=s.nodes;times[idx]=chrono::duration<double>(t1-t0).count();
      ostringstream oss;oss<<"pat=";for(int m:s.best_pat)oss<<m<<",";oss<<" assign=";for(int q:s.best_assign)oss<<q<<",";
      oss<<" poolmax="<<s.max_pool_prime<<" poolcomplete="<<s.pool_complete<<" qcap="<<s.pool_scan_limit;
      infos[idx]=oss.str();
    }
  };
  vector<thread>th;for(int i=0;i<nthreads;i++)th.emplace_back(worker);
  for(auto&t:th)t.join();
  double sum=0;
  for(size_t i=0;i<ps.size();i++){sum+=logs[i]/log(10.0);printf("%d log10=%.10f nodes=%lld time=%.3f %s\n",ps[i],logs[i]/log(10.0),nodesv[i],times[i],infos[i].c_str());}
  printf("SUM log10=%.12f mantissa=%.8f exp=%d\n",sum,pow(10,sum-floor(sum)),(int)floor(sum));
  vector<size_t>idx(ps.size());iota(idx.begin(),idx.end(),0);
  sort(idx.begin(),idx.end(),[&](size_t a,size_t b){return times[a]>times[b];});
  printf("WORST:\n");
  for(int i=0;i<min<size_t>(20,idx.size());i++)printf("%d time=%.3f nodes=%lld\n",ps[idx[i]],times[idx[i]],nodesv[idx[i]]);
  return 0;
}

"""


def _factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def _is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1 if i == 2 else 2
    return True


def _verify_assignment(p, pattern, assign):
    """Check prod(e_i+1)=p-1 and that the types cover all deltas."""
    assert math.prod(pattern) == p - 1
    assert len(pattern) == len(assign)
    assert len(set(assign)) == len(assign)
    assert all(_is_prime(q) and q != p for q in assign)
    fac = _factorize(p - 1)
    ls = list(fac)
    es = [fac[l] for l in ls]

    def alpha(q):
        out = []
        for l, e in zip(ls, es):
            t = 0
            while t < e and pow(q, (p - 1) // (l ** (t + 1)), p) == 1:
                t += 1
            out.append(t)
        return tuple(out)

    def uvec(m):
        out = []
        for l in ls:
            c = 0
            while m % l == 0:
                m //= l
                c += 1
            out.append(c)
        return tuple(out)

    deltas = list(itertools.product(*[range(e + 1) for e in es]))
    covered = set()
    for m, q in zip(pattern, assign):
        al = alpha(q)
        u = uvec(m)
        for d in deltas:
            if all(d[j] <= al[j] + u[j] for j in range(len(ls))) and not all(
                d[j] <= al[j] for j in range(len(ls))
            ):
                covered.add(d)
    assert len(covered) == len(deltas) - 1


def solve(limit=20000):
    getcontext().prec = 50
    threads = str(min(4, os.cpu_count() or 1))
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "solver.cpp")
        exe = os.path.join(tmp, "solver")
        with open(src, "w") as fh:
            fh.write(CPP_SOURCE)
        subprocess.run(
            ["g++", "-O3", "-std=c++17", "-pthread", "-o", exe, src],
            check=True,
        )
        out = subprocess.run(
            [exe, "3", str(limit), threads],
            check=True,
            capture_output=True,
            text=True,
        ).stdout

    rows = []
    for line in out.splitlines():
        m = re.match(
            r"(\d+) log10=[0-9.]+ nodes=\d+ time=[0-9.]+ "
            r"pat=([0-9,]+) assign=([0-9,]+) ",
            line,
        )
        if m:
            p = int(m.group(1))
            pattern = [int(x) for x in m.group(2).strip(",").split(",") if x]
            assign = [int(x) for x in m.group(3).strip(",").split(",") if x]
            rows.append((p, pattern, assign))

    # S(2)=1 contributes nothing.  Verify every assignment and the
    # two given checkpoints, then sum log10 S(p) in high precision.
    total = Decimal(0)
    t20 = 1
    t100 = Decimal(0)
    ln10 = Decimal(10).ln()
    for p, pattern, assign in rows:
        _verify_assignment(p, pattern, assign)
        log10_s = sum(
            Decimal(m - 1) * Decimal(q).ln() / ln10
            for m, q in zip(pattern, assign)
        )
        total += log10_s
        if p < 20:
            t20 *= math.prod(q ** (m - 1) for m, q in zip(pattern, assign))
        if p < 100:
            t100 += log10_s
    if limit > 100:
        assert t20 == 1348422598656
        mant100 = 10 ** (t100 - int(t100))
        assert f"{mant100:.5f}" == "1.37451"
        assert int(t100) == 123

    exponent = int(total)
    mantissa = 10 ** (total - exponent)
    return f"{mantissa:.5f}e{exponent}"


if __name__ == "__main__":
    print(solve())

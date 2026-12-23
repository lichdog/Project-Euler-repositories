"""Minimum Area of a Convex Grid Polygon.

Minimum area of a strictly convex lattice polygon with 1000 vertices
and both horizontal and vertical symmetry.

Approach: in one quadrant the chain from the top edge to the side edge
consists of edge vectors (p_i,-q_i) with p_i,q_i>0, distinct slopes
q_i/p_i in increasing order; at an optimum each vector is primitive.
With top/side half-edges of length 1/2 (centre at a half-integer
point) there are k=249 such vectors and the area is
    1 + 2S,  S = sum(p_i+q_i+p_i q_i) + 2 sum_{i<j} p_i q_j.
The alternative with vertices on both axes has k=250 vectors and area
2S' with S' = sum(p_i q_i) + 2 sum_{i<j} p_i q_j; other centre parities
are dominated.  Sorting candidate primitive vectors by slope, a DP
over (count, sum of p_i) minimises S, since appending (p,q) costs
p+q+pq+2q*(previous p-sum); states with both larger p-sum and larger
cost are pruned as dominated.  Candidates with p,q<=50 are used; the
optimum is unchanged from bound 40 to 60 in testing, and the DP
reproduces A(8)=7, A(40)=1039 and A(100)=17473.

Answer: 18397727
https://projecteuler.net/problem=742
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
typedef long long ll;
typedef struct { int p, q; } Vec;
static int cmpvec(const void *a, const void *b){
    const Vec *x=a, *y=b;
    ll l=(ll)x->q*y->p, r=(ll)y->q*x->p;
    return l<r?-1:l>r?1:0;
}
static int gcd(int a,int b){ while(b){int t=a%b;a=b;b=t;} return a; }
/* model 0: area = 1+2S with S including p+q terms; model 1: area = 2S */
static ll best_area(int K, int B, int model){
    Vec *cand=malloc(sizeof(Vec)*B*B);
    int nc=0;
    for(int p=1;p<=B;p++) for(int q=1;q<=B;q++)
        if(gcd(p,q)==1) cand[nc++]=(Vec){p,q};
    qsort(cand,nc,sizeof(Vec),cmpvec);
    int Pmax=K*B;
    ll *dp=malloc(sizeof(ll)*(K+1)*(Pmax+1));
    for(ll i=0;i<(ll)(K+1)*(Pmax+1);i++) dp[i]=LLONG_MAX/4;
    dp[0]=0;
    int **active=malloc(sizeof(int*)*(K+1));
    int *asize=calloc(K+1,sizeof(int));
    int *acap=malloc(sizeof(int)*(K+1));
    for(int c=0;c<=K;c++){ acap[c]=1024; active[c]=malloc(sizeof(int)*acap[c]); }
    active[0][asize[0]++]=0;
    int *pending=malloc(sizeof(int)*(Pmax+1));
    int *merged=malloc(sizeof(int)*(Pmax+1));
    for(int idx=0;idx<nc;idx++){
        int p=cand[idx].p, q=cand[idx].q;
        ll add=(ll)p*q + (model==0 ? p+q : 0);
        int cmax = idx<K-1 ? idx : K-1;
        for(int c=cmax;c>=0;c--){
            if(asize[c]==0) continue;
            ll *src=dp+(ll)c*(Pmax+1);
            ll *dst=dp+(ll)(c+1)*(Pmax+1);
            int psz=0;
            for(int i=0;i<asize[c];i++){
                int P=active[c][i];
                ll cost=src[P];
                if(cost>=LLONG_MAX/8) continue;
                int np=P+p;
                ll ncst=cost+add+2LL*P*q;
                if(ncst<dst[np]) dst[np]=ncst;
                pending[psz++]=np;
            }
            int i=0,j=0,msz=0;
            while(i<asize[c+1]||j<psz){
                int P;
                if(j>=psz||(i<asize[c+1]&&active[c+1][i]<pending[j])) P=active[c+1][i++];
                else if(i>=asize[c+1]||pending[j]<active[c+1][i]) P=pending[j++];
                else { P=active[c+1][i]; i++; j++; }
                merged[msz++]=P;
            }
            ll best=LLONG_MAX/4;
            int nsz=0;
            for(int t=0;t<msz;t++){
                int P=merged[t];
                ll cost=dst[P];
                if(cost<best){ best=cost; merged[nsz++]=P; }
                else dst[P]=LLONG_MAX/4;
            }
            if(nsz>acap[c+1]){
                acap[c+1]=nsz*2;
                active[c+1]=realloc(active[c+1],sizeof(int)*acap[c+1]);
            }
            memcpy(active[c+1],merged,sizeof(int)*nsz);
            asize[c+1]=nsz;
        }
    }
    ll best=LLONG_MAX/4;
    ll *dst=dp+(ll)K*(Pmax+1);
    for(int i=0;i<asize[K];i++){
        int P=active[K][i];
        if(dst[P]<best) best=dst[P];
    }
    return model==0 ? 1+2*best : 2*best;
}
int main(void){
    if(best_area(1,15,0)!=7) return 1;
    if(best_area(9,15,0)!=1039) return 1;
    if(best_area(24,20,0)!=17473) return 1;
    ll a=best_area(249,50,0);
    ll b=best_area(250,50,1);
    printf("%lld\n", a<b?a:b);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", src, "-o", exe], check=True)
        ans = int(subprocess.check_output([exe], text=True))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

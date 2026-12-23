"""Problem 994: Number of triangles formed by all segments joining m points on one line to n points on a parallel line, for huge m and n, modulo 10^9+7.
Approach: Triangles correspond to triples of segments pairwise intersecting and not concurrent; classifying by distinct endpoints gives a polynomial in m,n minus the number of collinear triples in the m-by-n grid. The collinear count is rewritten with gcd(a,b)-1 = sum of phi(d) over divisors d>=2, turning it into weighted totient sums sum phi(d)d^k, evaluated by a Du Jiao sieve in embedded C.
Answer: 350247268
Link: https://projecteuler.net/problem=994
"""
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll;
const ll MOD=1000000007LL;
static inline ll mulmod(ll a,ll b){ return (a*b)%MOD; }
ll pow_sum(ll N,int k){
    ll n=N%MOD;
    if(k==1) return mulmod(mulmod(n,(n+1)%MOD),500000004LL);
    if(k==2) return mulmod(mulmod(mulmod(n,(n+1)%MOD),(2*n+1)%MOD),166666668LL);
    ll t=mulmod(mulmod(n,(n+1)%MOD),500000004LL); return mulmod(t,t);
}
static inline ll range_pow_sum(ll l,ll r,int k){
    if(k==0) return (r-l+1)%MOD;
    ll v=pow_sum(r,k)-pow_sum(l-1,k);
    return v<0?v+MOD:v;
}
int V;
uint32_t *pref0,*pref1,*pref2;
typedef struct { ll key; ll v[3]; int used; } Entry;
Entry *table; size_t tsize, tcount;
size_t hash_ll(ll x){ uint64_t z=(uint64_t)x+0x9e3779b97f4a7c15ULL; z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return (size_t)(z^(z>>31)); }
Entry* table_find(ll key,int create){
    size_t h=hash_ll(key)&(tsize-1);
    while(1){
        Entry*e=&table[h];
        if(!e->used){ if(create){e->used=1;e->key=key;tcount++;} return e; }
        if(e->key==key) return e;
        h=(h+1)&(tsize-1);
    }
}
void S_vals(ll N, ll out[3]){
    if(N<=V){ out[0]=pref0[N]; out[1]=pref1[N]; out[2]=pref2[N]; return; }
    Entry*e=table_find(N,0);
    if(e->used && e->key==N){ out[0]=e->v[0];out[1]=e->v[1];out[2]=e->v[2]; return; }
    ll res[3];
    res[0]=pow_sum(N,1); res[1]=pow_sum(N,2); res[2]=pow_sum(N,3);
    for(ll l=2;l<=N;){
        ll q=N/l; ll r=N/q;
        ll sq[3]; S_vals(q,sq);
        for(int k=0;k<3;k++){
            ll es=range_pow_sum(l,r,k);
            res[k]-=mulmod(es,sq[k]);
            if(res[k]<0)res[k]+=MOD;
        }
        l=r+1;
    }
    e=table_find(N,1); e->v[0]=res[0];e->v[1]=res[1];e->v[2]=res[2];
    out[0]=res[0];out[1]=res[1];out[2]=res[2];
}
ll comb2(ll n){ n%=MOD; return mulmod(mulmod(n,(n+MOD-1)%MOD),500000004LL); }
ll comb3(ll n){ n%=MOD; return mulmod(mulmod(mulmod(n,(n+MOD-1)%MOD),(n+MOD-2)%MOD),166666668LL); }
int main(int argc,char**argv){
    ll m=atoll(argv[1]), n=atoll(argv[2]); V=atoi(argv[3]);
    int *phi=malloc((V+1)*sizeof(int)); int *primes=malloc((V+1)*sizeof(int)); char *comp=calloc(V+1,1);
    int pc=0; phi[0]=0; if(V>=1)phi[1]=1;
    for(int i=2;i<=V;i++){
        if(!comp[i]){primes[pc++]=i;phi[i]=i-1;}
        for(int j=0;j<pc;j++){ long long p=primes[j]; if(i*p>V)break; comp[i*p]=1;
            if(i%p==0){phi[i*p]=phi[i]*(int)p;break;} else phi[i*p]=phi[i]*(int)(p-1); }
    }
    pref0=malloc((V+1)*sizeof(uint32_t));pref1=malloc((V+1)*sizeof(uint32_t));pref2=malloc((V+1)*sizeof(uint32_t));
    pref0[0]=pref1[0]=pref2[0]=0;
    for(int i=1;i<=V;i++){
        ll ph=phi[i]%MOD, ii=i%MOD;
        pref0[i]=(pref0[i-1]+ph)%MOD;
        pref1[i]=(pref1[i-1]+ph*ii)%MOD;
        pref2[i]=(pref2[i-1]+ph*ii%MOD*ii)%MOD;
    }
    free(phi);free(primes);free(comp);
    tsize=1<<21; table=calloc(tsize,sizeof(Entry));
    ll L=0;
    ll dmax=m-1<n-1?m-1:n-1;
    for(ll l=2;l<=dmax;){
        ll A=(m-1)/l, B=(n-1)/l;
        ll r1=(m-1)/A, r2=(n-1)/B; ll r=r1<r2?r1:r2; if(r>dmax)r=dmax;
        ll sr[3],sl[3]; S_vals(r,sr); S_vals(l-1,sl);
        ll s[3];
        for(int k=0;k<3;k++){ s[k]=sr[k]-sl[k]; if(s[k]<0)s[k]+=MOD; }
        ll mA=mulmod(m%MOD,A%MOD), nB=mulmod(n%MOD,B%MOD);
        ll acoef=mulmod(mulmod(A%MOD,(A+1)%MOD),500000004LL);
        ll bcoef=mulmod(mulmod(B%MOD,(B+1)%MOD),500000004LL);
        ll c0=mulmod(mA,nB);
        ll c1=mulmod(mA,bcoef)+mulmod(nB,acoef); if(c1>=MOD)c1-=MOD;
        ll c2=mulmod(acoef,bcoef);
        ll contrib=mulmod(c0,s[0])-mulmod(c1,s[1])+mulmod(c2,s[2]);
        L=(L+contrib)%MOD;
        l=r+1;
    }
    if(L<0)L+=MOD;
    ll poly=(2*mulmod(comb2(m),comb2(n)) + 2*mulmod(comb2(m),comb3(n)) + 2*mulmod(comb3(m),comb2(n)) + mulmod(comb3(m),comb3(n)))%MOD;
    ll ans=poly-L; if(ans<0)ans+=MOD;
    printf("%lld\n",ans);
    return 0;
}
'''

def _run(exe, m, n, sieve_limit):
    out = subprocess.run([str(exe), str(m), str(n), str(sieve_limit)],
                         check=True, capture_output=True, text=True).stdout
    return int(out.strip())

def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "p994.c"
        exe = Path(tmp) / "p994"
        src.write_text(C_SOURCE)
        subprocess.run(["gcc", "-O2", str(src), "-o", str(exe)],
                       check=True, capture_output=True, text=True)
        assert _run(exe, 2, 3, 10) == 8
        assert _run(exe, 3, 5, 10) == 146
        assert _run(exe, 12, 23, 10) == 756716
        return _run(exe, 1234 * 10 ** 8, 2345 * 10 ** 8, 24000000)

if __name__ == "__main__":
    print(solve())

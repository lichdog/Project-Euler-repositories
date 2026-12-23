"""Problem 990: Number of addition-equation strings of length at most 50, modulo 10^9+7.
Approach: Digit DP from least significant digit with carry: state is how many terms on each side are still open, the carry, and total length used. At each digit position some open terms end (leading digit 1-9) and the rest continue (digit 0-9); digit-sum distributions for the two sides are precomputed and combined through the carry equation. Implemented in embedded C.
Answer: 50322750
Link: https://projecteuler.net/problem=990
"""
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
const ll MOD=1000000007LL;
int Nmax;
ll Csmall[30][30];
ll poly[26][26][226];
int *wcache[26][26][26][26];
int *getW(int a,int ap,int b,int bp){
    if(wcache[a][ap][b][bp]) return wcache[a][ap][b][bp];
    int sz=9*(a+b)+1;
    int *w=calloc(sz,sizeof(int));
    for(int x=0;x<=9*a;x++) if(poly[a][ap][x])
        for(int y=0;y<=9*b;y++) if(poly[b][bp][y]){
            int idx=x-y+9*b;
            w[idx]=(w[idx]+poly[a][ap][x]*poly[b][bp][y])%MOD;
        }
    wcache[a][ap][b][bp]=w;
    return w;
}
static int dp[26][26][61][51];
static int ndp[26][26][61][51];
int main(int argc,char**argv){
    Nmax=atoi(argv[1]);
    for(int i=0;i<30;i++){Csmall[i][0]=Csmall[i][i]=1;for(int j=1;j<i;j++){Csmall[i][j]=(Csmall[i-1][j-1]+Csmall[i-1][j])%MOD;}}
    for(int a=0;a<=25;a++) for(int ap=0;ap<=a;ap++){
        ll cur[226]={0};cur[0]=1;int curmax=0;
        for(int t=0;t<ap;t++){ll nxt[226]={0};for(int s=0;s<=curmax;s++)for(int d=0;d<=9;d++)nxt[s+d]=(nxt[s+d]+cur[s])%MOD;memcpy(cur,nxt,sizeof(cur));curmax+=9;}
        for(int t=0;t<a-ap;t++){ll nxt[226]={0};for(int s=0;s<=curmax;s++)for(int d=1;d<=9;d++)nxt[s+d]=(nxt[s+d]+cur[s])%MOD;memcpy(cur,nxt,sizeof(cur));curmax+=9;}
        memcpy(poly[a][ap],cur,sizeof(cur));
    }
    for(int a=1;a<=25;a++)for(int b=1;b<=25-a;b++){
        int used=a+b-1;
        if(used<=Nmax) dp[a][b][30][used]=1;
    }
    ll answer=0;
    for(int pos=0;pos<60;pos++){
        memset(ndp,0,sizeof(ndp));
        long long states=0;
        for(int a=0;a<=25;a++)for(int b=0;b<=25-a;b++){
            if(a+b==0)continue;
            for(int carry=-30;carry<=30;carry++)for(int used=0;used<=Nmax;used++){
                int val=dp[a][b][carry+30][used];
                if(!val)continue;
                states++;
                int used2=used+a+b;
                if(used2>Nmax)continue;
                for(int ap=0;ap<=a;ap++)for(int bp=0;bp<=b;bp++){
                    int *w=getW(a,ap,b,bp);
                    ll comb=Csmall[a][ap]*Csmall[b][bp]%MOD;
                    ll base=val*comb%MOD;
                    int lo=carry-9*b, hi=carry+9*a;
                    int cp_lo=lo/10;
                    while(10*cp_lo<lo)cp_lo++;
                    while(10*(cp_lo-1)>=lo)cp_lo--;
                    for(int cp=cp_lo;10*cp<=hi;cp++){
                        int delta=10*cp-carry;
                        int coeff=w[delta+9*b];
                        if(!coeff)continue;
                        ll add=base*coeff%MOD;
                        if(ap==0&&bp==0){
                            if(cp==0) answer=(answer+add)%MOD;
                        }else{
                            if(cp<-30||cp>30)continue;
                            int *cell=&ndp[ap][bp][cp+30][used2];
                            *cell=(*cell+add)%MOD;
                        }
                    }
                }
            }
        }
        memcpy(dp,ndp,sizeof(dp));
        if(states==0)break;
    }
    printf("%lld\n",answer);
    return 0;
}
'''

def _run(exe, n):
    out = subprocess.run([str(exe), str(n)], check=True, capture_output=True, text=True).stdout
    return int(out.strip())

def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "p990.c"
        exe = Path(tmp) / "p990"
        src.write_text(C_SOURCE)
        subprocess.run(["gcc", "-O2", str(src), "-o", str(exe)],
                       check=True, capture_output=True, text=True)
        assert _run(exe, 3) == 9
        assert _run(exe, 5) == 171
        assert _run(exe, 7) == 4878
        return _run(exe, 50)

if __name__ == "__main__":
    print(solve())

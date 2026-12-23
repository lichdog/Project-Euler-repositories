"""Binary partitions of 7^777 modulo 10^9+7.

https://projecteuler.net/problem=890

Approach: let p(n) be the number of partitions of n into powers
of two, and let S_k be its k-fold prefix sum (S_0=p,
S_{k+1}(m)=sum_{j<=m} S_k(j)).  Since p(2m)=p(2m+1)=S_1(m),
prefix sums at doubled arguments can be expressed through
prefix sums at the original argument: with
B_k(m)=S_k(2m+1),
    B_k(m) = sum_{ceil(k/2)<=j<=k}
             C(j,k-j) 2^(2j-k) (-1)^(k-j) S_{j+1}(m),
and S_k(2m) = B_k(m)-B_{k-1}(m).  (This identity is proved by
induction on k from S_k(2m+1)-S_k(2m-1)=S_{k-1}(2m)+S_{k-1}(2m+1)
and the corresponding identity for B_{k-1}.)
Writing m_i=floor(N/2^i), we compute S_k(m_i) for k<=i starting
from m_L=0 (where every S_k is 1) and working down to i=0,
using the binary expansion of N to choose between the odd and
even formulas at each step.  N=7^777 has 2182 bits, so the
total work is about L^3/12 modular multiply-adds, done in an
embedded C helper.  Checks: p(7)=6 and
p(7^7) mod (10^9+7) = 144548435.

Answer: 820442179
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
const ll MOD=1000000007LL;
static ll modpow(ll a,ll e){ll r=1;while(e){if(e&1)r=r*a%MOD;a=a*a%MOD;e>>=1;}return r;}
int main(int argc,char**argv){
    const char *bits=argv[1];
    int L=strlen(bits);
    ll *fact=malloc((L+2)*sizeof(ll));
    ll *invfact=malloc((L+2)*sizeof(ll));
    ll *pow2=malloc((2*L+2)*sizeof(ll));
    fact[0]=1; for(int i=1;i<=L+1;i++)fact[i]=fact[i-1]*i%MOD;
    invfact[L+1]=modpow(fact[L+1],MOD-2);
    for(int i=L+1;i>0;i--)invfact[i-1]=invfact[i]*i%MOD;
    pow2[0]=1; for(int i=1;i<=2*L+1;i++)pow2[i]=pow2[i-1]*2%MOD;
    /* coeff[k][j] for ceil(k/2)<=j<=k, stored flat with stride L+1 */
    int *coeff=calloc((size_t)(L+1)*(L+1),sizeof(int));
    for(int k=0;k<=L;k++){
        for(int j=(k+1)/2;j<=k;j++){
            ll c=fact[j]*invfact[k-j]%MOD*invfact[2*j-k]%MOD;
            c=c*pow2[2*j-k]%MOD;
            if((k-j)%2)c=MOD-c;
            coeff[(size_t)k*(L+1)+j]=(int)c;
        }
    }
    int *next=malloc((L+2)*sizeof(int));
    int *cur=malloc((L+2)*sizeof(int));
    int *B=malloc((L+2)*sizeof(int));
    for(int i=0;i<=L+1;i++)next[i]=1;
    for(int i=L;i>=1;i--){
        int kmax=i-1;
        int bit=bits[L-i]-'0'; /* bit_{i-1} of N */
        for(int k=0;k<=kmax;k++){
            __int128 acc=0;
            int *row=&coeff[(size_t)k*(L+1)];
            for(int j=(k+1)/2;j<=k;j++)
                acc+=(__int128)row[j]*next[j+1];
            B[k]=(int)(acc%MOD);
        }
        cur[0]=next[1];
        for(int k=1;k<=kmax;k++){
            int v=bit?B[k]:B[k]-B[k-1];
            cur[k]=v<0?v+(int)MOD:v;
        }
        int *tmp=next;next=cur;cur=tmp;
    }
    printf("%d\n",next[0]);
    return 0;
}
"""


def p_mod(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src],
                       check=True, capture_output=True, timeout=300)
        out = subprocess.run([exe, bin(n)[2:]], check=True,
                             capture_output=True, text=True, timeout=3600)
        return int(out.stdout.strip())


def solve():
    assert p_mod(7) == 6
    assert p_mod(7 ** 7) == 144548435
    return p_mod(7 ** 777)


if __name__ == "__main__":
    print(solve())

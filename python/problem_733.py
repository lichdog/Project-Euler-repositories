"""Ascending Subsequences.

Sum modulo 1,000,000,007 of the terms of all strictly ascending
subsequences of length 4 among the first 10^6 values of
a_i = 153^i mod 10,000,019.

Approach: coordinate-compress the values and maintain Fenwick trees
over value rank holding, for subsequence lengths 1..3, the count and
the sum of terms over ascending subsequences ending at each value.
Each new term queries the prefix below its rank to extend lengths
1..3 and to accumulate length-4 sums, then updates its own rank.
All arithmetic is modulo the prime.  A C helper does the work; it
reproduces S(6)=94513710 and S(100)=4465488724217 (modulo the prime).

Answer: 574368578
https://projecteuler.net/problem=733
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static int cmpint(const void *a, const void *b){
    int x=*(const int*)a, y=*(const int*)b;
    return (x>y)-(x<y);
}
/* Fenwick tree with 6 channels: cnt1,sum1,cnt2,sum2,cnt3,sum3 (mod MOD) */
static int *bit;
static int bitn;
static void bit_add(int idx, ll d[6]){
    for(; idx<=bitn; idx += idx & -idx){
        int *node = bit + (size_t)idx*6;
        for(int c=0;c<6;c++){ ll v=node[c]+d[c]; if(v>=MOD)v-=MOD; node[c]=(int)v; }
    }
}
static void bit_sum(int idx, ll out[6]){
    for(int c=0;c<6;c++) out[c]=0;
    for(; idx>0; idx -= idx & -idx){
        int *node = bit + (size_t)idx*6;
        for(int c=0;c<6;c++){ out[c]+=node[c]; if(out[c]>=MOD)out[c]-=MOD; }
    }
}
static ll S_of(int n){
    int *a = malloc(sizeof(int)*n);
    int *sorted = malloc(sizeof(int)*n);
    ll v=1;
    for(int i=0;i<n;i++){ v = v*153 % 10000019LL; a[i]=(int)v; sorted[i]=(int)v; }
    qsort(sorted,n,sizeof(int),cmpint);
    int uniq=0;
    for(int i=0;i<n;i++) if(i==0||sorted[i]!=sorted[i-1]) sorted[uniq++]=sorted[i];
    /* rank lookup by value */
    int *rank = malloc(sizeof(int)*10000019);
    for(int i=0;i<uniq;i++) rank[sorted[i]]=i+1;
    bitn = uniq;
    bit = calloc((size_t)(bitn+2)*6, sizeof(int));
    ll total=0;
    for(int i=0;i<n;i++){
        int r = rank[a[i]];
        ll q[6]; bit_sum(r-1,q);
        ll cnt1=q[0],sum1=q[1],cnt2=q[2],sum2=q[3],cnt3=q[4],sum3=q[5];
        ll av=a[i]%MOD;
        total = (total + av*cnt3 + sum3) % MOD;
        ll d[6];
        d[0]=1; d[1]=av;
        d[2]=cnt1; d[3]=(av*cnt1+sum1)%MOD;
        d[4]=cnt2; d[5]=(av*cnt2+sum2)%MOD;
        bit_add(r,d);
    }
    free(a);free(sorted);free(rank);free(bit);
    return total;
}
int main(void){
    if(S_of(6)!=94513710LL) return 1;
    if(S_of(100)!=4465488724217LL%MOD) return 1;
    printf("%lld\n", S_of(1000000));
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

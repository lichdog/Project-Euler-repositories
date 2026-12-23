"""Near Power Sums.

Sum of all near power sum numbers with at most 16 digits: numbers n
for which the sum of the k-th powers of the decimal digits equals
n+1 or n-1 for some positive integer k.

Approach: enumerate digit-count vectors (c_0,...,c_9) with total
length at most 16 (about 7.7 million).  For each vector only a few
values of k can put P = sum c_i i^k within 1 of a number with that
many digits, bounded using the largest digit present; test whether
P-1 or P+1 has exactly the given digit counts.  Collect, deduplicate
and sum the hits in a C helper.  It reproduces S(2)=110 and
S(6)=2562701.

Answer: 13459471903176422
https://projecteuler.net/problem=749
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
typedef unsigned long long ull;
typedef __int128 i128;
static int max_digits;
static int counts[10];
static ull *found;
static size_t found_n, found_cap;
/* powers[d][k], capped above 10^16+1 */
static ull pw[10][65];
static const ull CAP = 10000000000000001ULL; /* 10^16+1 */

static void add_found(ull n){
    if(found_n==found_cap){
        found_cap = found_cap?found_cap*2:1024;
        found = realloc(found, sizeof(ull)*found_cap);
    }
    found[found_n++]=n;
}
static int digit_counts_match(ull n, int ell){
    int c[10]={0};
    if(n==0) c[0]=1;
    int digits=0;
    while(n>0){ c[n%10]++; n/=10; digits++; }
    if(n==0 && digits==0) digits=1;
    if(digits!=ell) return 0;
    for(int d=0;d<10;d++) if(c[d]!=counts[d]) return 0;
    return 1;
}
static void process(int ell){
    if(ell==0) return;
    int dmax=9;
    while(dmax>0 && counts[dmax]==0) dmax--;
    ull lo=1;
    for(int i=1;i<ell;i++) lo*=10;
    if(ell==1) lo=0;
    ull hi=lo*10; if(ell==1) hi=10;
    /* k range: ell*dmax^k >= lo-1 (roughly) and dmax^k <= hi+1 */
    for(int k=1;k<65;k++){
        if(dmax>=2 && pw[dmax][k] > hi+1) break;
        i128 P=0;
        int over=0;
        for(int d=0;d<10;d++) if(counts[d]){
            P += (i128)counts[d]*pw[d][k];
            if(P > (i128)hi+1){ over=1; break; }
        }
        if(over){
            if(dmax>=2) {
                /* P only grows with k if some digit >=2 is present;
                   but the overrun may come from a smaller digit while
                   dmax term alone is still in range: still monotone. */
                break;
            }
            continue;
        }
        if(P+1 < lo) continue;
        ull Pv=(ull)P;
        if(Pv>=1 && digit_counts_match(Pv-1,ell)) add_found(Pv-1);
        if(digit_counts_match(Pv+1,ell)) add_found(Pv+1);
        if(dmax<=1) break; /* P constant in k */
    }
}
static void rec(int digit, int remaining, int ell){
    if(digit<0){ process(ell); return; }
    for(int c=0;c<=remaining;c++){
        counts[digit]=c;
        rec(digit-1, remaining-c, ell+c);
    }
    counts[digit]=0;
}
static int cmpull(const void *a, const void *b){
    ull x=*(const ull*)a, y=*(const ull*)b;
    return (x>y)-(x<y);
}
static i128 S_of(int d){
    max_digits=d;
    found_n=0;
    memset(counts,0,sizeof(counts));
    rec(9,d,0);
    qsort(found,found_n,sizeof(ull),cmpull);
    i128 total=0;
    for(size_t i=0;i<found_n;i++)
        if(i==0||found[i]!=found[i-1]) total+=found[i];
    return total;
}
int main(void){
    for(int d=0;d<10;d++){
        pw[d][0]=1;
        for(int k=1;k<65;k++){
            i128 v=(i128)pw[d][k-1]*d;
            pw[d][k]= v>CAP?CAP+1:(ull)v;
        }
    }
    if(S_of(2)!=110) return 1;
    if(S_of(6)!=2562701) return 1;
    i128 ans=S_of(16);
    char buf[64]; int pos=0;
    if(ans==0) buf[pos++]='0';
    char rev[64]; int rp=0;
    while(ans>0){ rev[rp++]='0'+(int)(ans%10); ans/=10; }
    while(rp) buf[pos++]=rev[--rp];
    buf[pos]=0;
    printf("%s\n",buf);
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

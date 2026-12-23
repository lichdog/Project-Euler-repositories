"""Problem 943: Self Describing Sequences.

Approach: Group the runs of the sequence hierarchically: a level-1 block
is a group of s runs each of length v, with run values alternating from
a starting value w, and a level-m block is a group of s level-(m-1)
blocks.  A block is described by a short state (p0, p1, ..., pm, w) with
each pi in {a, b}: p0 = s, p1 = v, and pi+1 records the parity information
needed to determine the states of the sub-blocks, whose parameters evolve
by explicit flip rules depending on the parities of the pi and on the
parity of the sum of the entries in smaller blocks.  With memoisation on
(level, state) in C, the length, the number of a's, the number of runs
and those parities are computed for every block state that actually
occurs; taking the level large enough that the first block covers the
required prefix and then descending into the block containing position N
gives the exact prefix sum T(a, b, N) for each pair.  The worst pair
(2, 3) needs about 2.7 million states; all 49,062 pairs together need
about 11 million.
Answer: 1038733707
Link: https://projecteuler.net/problem=943
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll;
typedef unsigned long long ull;
int A,B;
typedef struct { ll len,ca,runs; ull P; } Agg;
typedef struct { ull key; Agg val; int used; } Entry;
Entry *table; size_t cap,mask_table,count_states;
static inline ull hash64(ull x){ x^=x>>33;x*=0xff51afd7ed558ccdULL;x^=x>>33;x*=0xc4ceb9fe1a85ec53ULL;x^=x>>33;return x; }
void table_init(size_t c){cap=c;mask_table=c-1;count_states=0;table=calloc(cap,sizeof(Entry));}
void table_grow(){
 Entry *old=table;size_t ocap=cap;cap*=2;mask_table=cap-1;table=calloc(cap,sizeof(Entry));
 for(size_t i=0;i<ocap;i++)if(old[i].used){
   size_t h=hash64(old[i].key)&mask_table;
   while(table[h].used)h=(h+1)&mask_table;
   table[h]=old[i];
 }
 free(old);
}
Agg agg(int m,ull mask,int w);
Agg agg(int m,ull mask,int w){
 ull key=(mask<<7)|((ull)m<<1)|(ull)w;
 size_t h=hash64(key)&mask_table;
 while(table[h].used){
   if(table[h].key==key)return table[h].val;
   h=(h+1)&mask_table;
 }
 // compute
 Agg res; res.len=res.ca=res.runs=0;res.P=0;
 int p0=(mask&1)?B:A;
 int p1=((mask>>1)&1)?B:A;
 if(m==1){
   res.len=(ll)p0*p1;res.runs=p0;
   ll aruns=(w==0)?(p0+1)/2:p0/2;
   res.ca=(ll)p1*aruns;
   ll sumx=(ll)A*res.ca+(ll)B*(res.len-res.ca);
   res.P=(ull)(sumx&1)<<1;
 }else{
   ull base=(mask>>1)&((m>=64)?~0ULL:(((1ULL<<m)-1)));
   ull F=0;int cw=w;
   for(int t=0;t<p0;t++){
     ull cmask=base^F;
     Agg c=agg(m-1,cmask,cw);
     res.len+=c.len;res.ca+=c.ca;res.runs+=c.runs;
     if(c.runs&1)cw^=1;
     ull D=(1ULL<<1);
     if(p1&1)D|=1ULL<<2;
     int p1child=((cmask>>1)&1)?B:A;
     if((p1&1)&&(p1child&1))D|=1ULL<<3;
     D |= (c.P<<3);
     if(m<64)D &= ((1ULL<<m)-1);
     F ^= D;
   }
   ll sumx=(ll)A*res.ca+(ll)B*(res.len-res.ca);
   ull trunc_mask=mask&((1ULL<<m)-1);
   Agg pagg=agg(m-1,trunc_mask,(int)((mask>>m)&1));
   res.P=pagg.P|((ull)(sumx&1)<<m);
 }
 if((count_states+1)*10>cap*7)table_grow();
 h=hash64(key)&mask_table;
 while(table[h].used)h=(h+1)&mask_table;
 table[h].used=1;table[h].key=key;table[h].val=res;count_states++;
 return res;
}
ll prefix_ca(int m,ull mask,int w,ll N){
 if(N==0)return 0;
 int p0=(mask&1)?B:A;
 int p1=((mask>>1)&1)?B:A;
 if(m==1){
   ll full=N/p1,rem=N%p1;
   ll aruns=(w==0)?(full+1)/2:full/2;
   ll ca=(ll)p1*aruns;
   int nextw=w^(full&1);
   if(nextw==0)ca+=rem;
   return ca;
 }
 ull base=(mask>>1)&((1ULL<<m)-1);
 ull F=0;int cw=w;ll ca=0;
 for(int t=0;t<p0;t++){
   ull cmask=base^F;
   Agg c=agg(m-1,cmask,cw);
   if(N>c.len){ca+=c.ca;N-=c.len;}
   else{ca+=prefix_ca(m-1,cmask,cw,N);break;}
   if(c.runs&1)cw^=1;
   ull D=(1ULL<<1);
   if(p1&1)D|=1ULL<<2;
   int p1child=((cmask>>1)&1)?B:A;
   if((p1&1)&&(p1child&1))D|=1ULL<<3;
   D|=(c.P<<3);
   D&=((1ULL<<m)-1);
   F^=D;
 }
 return ca;
}
ll solve_pair(int a,int b,ll N,int *out_m,size_t *out_states){
 A=a;B=b;table_init(1<<12);
 int m=1;
 while(agg(m,0,0).len<N)m++;
 ll ca=prefix_ca(m,0,0,N);
 ll T=(ll)a*ca+(ll)b*(N-ca);
 if(out_m)*out_m=m;
 if(out_states)*out_states=count_states;
 free(table);
 return T;
}

int main(void){
    int m; size_t st;
    printf("%lld %lld %lld ",solve_pair(2,3,10,&m,&st),
           solve_pair(4,2,10000,&m,&st),solve_pair(5,8,1000000,&m,&st));
    ll N=22332223332233LL; const ll MOD=2233222333LL;
    ll ans=0;
    for(int a=2;a<=223;a++)for(int b=2;b<=223;b++)if(a!=b){
        ll T=solve_pair(a,b,N,&m,&st);
        ans=(ans+T%MOD)%MOD;
    }
    printf("%lld\n",ans);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    t1, t2, t3, answer = map(int, out.stdout.split())
    assert t1 == 25
    assert t2 == 30004
    assert t3 == 6499871
    return answer


if __name__ == "__main__":
    print(solve())

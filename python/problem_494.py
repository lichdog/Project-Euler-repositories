"""Problem 494: Number of distinct Collatz prefix families of length 90.
https://projecteuler.net/problem=494
Approach: Limiting order patterns of reverse Collatz paths give Fib(90) families; the remaining families come from the smallest possible last term 5 and are counted by enumerating its reverse tree and detecting order flips, using a small compiled helper for the enumeration.
"""
import os
import re
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int M;
static const double THETA=0.6131471927654585;
static _Thread_local double rec_s[128];
static _Thread_local u128 rec_x[128];
static _Thread_local int rec_n=0;
static int is_pow2(u128 x){return x && (x&(x-1))==0;}
static long long count_leaves(int depth,u128 x,int last_odd){
    if(depth==M-1 || x%3==0) return 1;
    long long total=count_leaves(depth+1,x*2,0);
    if(!last_odd && (long long)(x%6)==4){
        u128 x2=(x-1)/3;
        if(!is_pow2(x2)) total+=count_leaves(depth+1,x2,1);
    }
    return total;
}
static void dfs(int depth,u128 x,int last_odd,double s,int flip,long long *total,long long *extra){
    if(depth==M-1){(*total)++; if(flip)(*extra)++; return;}
    if(flip){
        long long c=count_leaves(depth,x,last_odd);
        *total+=c; *extra+=c; return;
    }
    int pos=0;
    while(pos<rec_n && rec_s[pos]<s) pos++;
    int inserted=0, removed_n=0;
    double removed_s[128]; u128 removed_x[128];
    if(!(pos>0 && rec_x[pos-1]>=x)){
        inserted=1;
        while(pos+removed_n<rec_n && rec_x[pos+removed_n]<=x) removed_n++;
        for(int i=0;i<removed_n;i++){removed_s[i]=rec_s[pos+i];removed_x[i]=rec_x[pos+i];}
        int tail_n=rec_n-(pos+removed_n);
        memmove(&rec_s[pos+1],&rec_s[pos+removed_n],tail_n*sizeof(double));
        memmove(&rec_x[pos+1],&rec_x[pos+removed_n],tail_n*sizeof(u128));
        rec_s[pos]=s;rec_x[pos]=x;rec_n=rec_n-removed_n+1;
    }
    {
        u128 x2=x*2; double s2=s+(1.0-THETA); int flip2=0;
        int i=rec_n-1; while(i>=0 && rec_s[i]>=s2)i--;
        if(i>=0 && rec_x[i]>x2)flip2=1;
        dfs(depth+1,x2,0,s2,flip2,total,extra);
    }
    if(!last_odd && (long long)(x%6)==4){
        u128 x2=(x-1)/3;
        if(!is_pow2(x2)){
            double s2=s-THETA; int flip2=0;
            int i=rec_n-1; while(i>=0 && rec_s[i]>=s2)i--;
            if(i>=0 && rec_x[i]>x2)flip2=1;
            dfs(depth+1,x2,1,s2,flip2,total,extra);
        }
    }
    if(inserted){
        int tail_n=rec_n-(pos+1);
        memmove(&rec_s[pos+removed_n],&rec_s[pos+1],tail_n*sizeof(double));
        memmove(&rec_x[pos+removed_n],&rec_x[pos+1],tail_n*sizeof(u128));
        for(int i=0;i<removed_n;i++){rec_s[pos+i]=removed_s[i];rec_x[pos+i]=removed_x[i];}
        rec_n=rec_n+removed_n-1;
    }
}
typedef struct{int depth;u128 x;int last_odd;double s;int flip;int rec_n;double rec_s[128];u128 rec_x[128];} Task;
static Task tasks[100000]; static int ntasks=0; static int split_depth;
static void gen(int depth,u128 x,int last_odd,double s,int flip){
    if(depth==split_depth){
        Task *t=&tasks[ntasks++];t->depth=depth;t->x=x;t->last_odd=last_odd;t->s=s;t->flip=flip;t->rec_n=rec_n;
        memcpy(t->rec_s,rec_s,sizeof(rec_s));memcpy(t->rec_x,rec_x,sizeof(rec_x));return;
    }
    long long dummy1=0,dummy2=0;
    // Use dfs machinery manually by temporarily setting M? Instead duplicate insertion logic via recursion with a flag: call gen children after inserting current.
    int pos=0;while(pos<rec_n && rec_s[pos]<s)pos++;
    int inserted=0,removed_n=0;double removed_s[128];u128 removed_x[128];
    if(!(pos>0 && rec_x[pos-1]>=x)){
        inserted=1;while(pos+removed_n<rec_n && rec_x[pos+removed_n]<=x)removed_n++;
        for(int i=0;i<removed_n;i++){removed_s[i]=rec_s[pos+i];removed_x[i]=rec_x[pos+i];}
        int tail_n=rec_n-(pos+removed_n);
        memmove(&rec_s[pos+1],&rec_s[pos+removed_n],tail_n*sizeof(double));
        memmove(&rec_x[pos+1],&rec_x[pos+removed_n],tail_n*sizeof(u128));
        rec_s[pos]=s;rec_x[pos]=x;rec_n=rec_n-removed_n+1;
    }
    {
        u128 x2=x*2;double s2=s+(1.0-THETA);int flip2=flip;
        if(!flip2){int i=rec_n-1;while(i>=0 && rec_s[i]>=s2)i--;if(i>=0 && rec_x[i]>x2)flip2=1;}
        gen(depth+1,x2,0,s2,flip2);
    }
    if(!last_odd && (long long)(x%6)==4){
        u128 x2=(x-1)/3;
        if(!is_pow2(x2)){
            double s2=s-THETA;int flip2=flip;
            if(!flip2){int i=rec_n-1;while(i>=0 && rec_s[i]>=s2)i--;if(i>=0 && rec_x[i]>x2)flip2=1;}
            gen(depth+1,x2,1,s2,flip2);
        }
    }
    if(inserted){
        int tail_n=rec_n-(pos+1);
        memmove(&rec_s[pos+removed_n],&rec_s[pos+1],tail_n*sizeof(double));
        memmove(&rec_x[pos+removed_n],&rec_x[pos+1],tail_n*sizeof(u128));
        for(int i=0;i<removed_n;i++){rec_s[pos+i]=removed_s[i];rec_x[pos+i]=removed_x[i];}
        rec_n=rec_n+removed_n-1;
    }
}
int main(int argc,char**argv){
    long long A=atoll(argv[1]);M=atoi(argv[2]);split_depth=atoi(argv[3]);
    gen(0,(u128)A,0,0.0,0);
    long long total=0,extra=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:total,extra)
    for(int i=0;i<ntasks;i++){
        rec_n=tasks[i].rec_n;memcpy(rec_s,tasks[i].rec_s,sizeof(rec_s));memcpy(rec_x,tasks[i].rec_x,sizeof(rec_x));
        long long t=0,e=0;
        dfs(tasks[i].depth,tasks[i].x,tasks[i].last_odd,tasks[i].s,tasks[i].flip,&t,&e);
        total+=t;extra+=e;
    }
    printf("A=%lld m=%d tasks=%d total=%lld extra=%lld\n",A,M,ntasks,total,extra);
    return 0;
}

"""


def extra_patterns():
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "collatz.c")
        binary = os.path.join(tmp, "collatz")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output(
            [binary, "5", "90", "35"], text=True, env=env
        )
    return int(re.search(r"extra=(\d+)", output).group(1))


def solve():
    a, b = 0, 1
    for _ in range(90):
        a, b = b, a + b
    return a + extra_patterns()


if __name__ == "__main__":
    print(solve())

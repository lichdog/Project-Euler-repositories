"""Problem 584: Expected number of people until four birthdays lie within a week.
https://projecteuler.net/problem=584
Approach: The expected stopping time is the sum over n of the probability that
n birthdays contain no forbidden cluster. Occupancy counts per day are tracked
by a DP over the counts in the previous seven days, remembering the first
week's profile so wraparound windows can be checked at the end; a small
compiled helper runs the DP.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int days, window, k, nmax, nstates;
static int *states;      /* nstates x window counts */
static int *state_sum;
static int *index_of;    /* base-k encoding -> state index or -1 */
static int encode(int *c){
    int code=0;
    for(int i=0;i<window;i++) code=code*k+c[i];
    return code;
}
static void gen(int pos,int rem,int *cur){
    if(pos==window){
        memcpy(states+nstates*window,cur,window*sizeof(int));
        int s=0; for(int i=0;i<window;i++) s+=cur[i];
        state_sum[nstates]=s;
        index_of[encode(cur)]=nstates;
        nstates++;
        return;
    }
    for(int c=0;c<=rem;c++){cur[pos]=c;gen(pos+1,rem-c,cur);}
}
int main(int argc,char**argv){
    days=atoi(argv[1]);window=atoi(argv[2]);k=atoi(argv[3]);nmax=atoi(argv[4]);
    int codes=1; for(int i=0;i<window;i++) codes*=k;
    /* upper bound on number of states */
    int cap=1; for(int i=0;i<window;i++) cap*=k;
    states=malloc(cap*window*sizeof(int));
    state_sum=malloc(cap*sizeof(int));
    index_of=malloc(codes*sizeof(int));
    for(int i=0;i<codes;i++) index_of[i]=-1;
    int *cur=malloc(window*sizeof(int));
    nstates=0; gen(0,k-1,cur);
    double *a=calloc(nmax+1,sizeof(double));
    double fact[16]; fact[0]=1; for(int i=1;i<16;i++) fact[i]=fact[i-1]*i;
    #pragma omp parallel
    {
        double *dp=calloc(nstates*(nmax+1),sizeof(double));
        double *nd=calloc(nstates*(nmax+1),sizeof(double));
        double *local=calloc(nmax+1,sizeof(double));
        #pragma omp for schedule(dynamic)
        for(int profile=0;profile<nstates;profile++){
            memset(dp,0,nstates*(nmax+1)*sizeof(double));
            double w=1;
            for(int i=0;i<window;i++) w/=fact[states[profile*window+i]];
            dp[profile*(nmax+1)+state_sum[profile]]=w;
            for(int day=window;day<days;day++){
                memset(nd,0,nstates*(nmax+1)*sizeof(double));
                for(int s=0;s<nstates;s++){
                    for(int c=0;c<k && state_sum[s]+c<k;c++){
                        int nc[16];
                        for(int i=0;i<window-1;i++) nc[i]=states[s*window+i+1];
                        nc[window-1]=c;
                        int ns=index_of[encode(nc)];
                        double inv=1.0/fact[c];
                        double *src=dp+s*(nmax+1);
                        double *dst=nd+ns*(nmax+1);
                        for(int n=0;n+c<=nmax;n++) if(src[n]) dst[n+c]+=src[n]*inv;
                    }
                }
                double *tmp=dp;dp=nd;nd=tmp;
            }
            /* wraparound windows of length window+1 */
            for(int s=0;s<nstates;s++){
                int ok=1;
                /* Windows wrapping past the year end: last t days joined
                   to the first window+1-t days, for t=1..window. */
                for(int t=1;t<=window && ok;t++){
                    int total=0;
                    for(int i=window-t;i<window;i++) total+=states[s*window+i];
                    for(int i=0;i<window+1-t;i++) total+=states[profile*window+i];
                    if(total>=k) ok=0;
                }
                if(!ok) continue;
                for(int n=0;n<=nmax;n++) local[n]+=dp[s*(nmax+1)+n];
            }
        }
        #pragma omp critical
        for(int n=0;n<=nmax;n++) a[n]+=local[n];
        free(dp);free(nd);free(local);
    }
    long double expected=0;
    long double factn=1, powdays=1;
    for(int n=0;n<=nmax;n++){
        if(n>0){factn*=n;powdays*=days;}
        long double p=(long double)a[n]*factn/powdays;
        expected+=p;
        if(n>0 && p<1e-15L && n>50) break;
    }
    printf("%.12Lf\n",expected);
    return 0;
}
"""


def expected_people(days=365, window=7, k=4, nmax=90):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "birthday.c")
        binary = os.path.join(tmp, "birthday")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output(
            [binary, str(days), str(window), str(k), str(nmax)],
            text=True,
            env=env,
        )
    return float(output)


def solve():
    return f"{expected_people():.8f}"


if __name__ == "__main__":
    print(solve())

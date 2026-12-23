"""Sum of smallest duodigit multiples up to 50000, in scientific notation.

https://projecteuler.net/problem=714

For each n, the smallest duodigit multiple is found by breadth-first
search over states (residue mod n, set of digits used so far), where
the digit set has at most two elements.  Starting from the one-digit
numbers in increasing order and appending digits in increasing order
means the first time residue 0 is generated, the corresponding string
is the shortest, then lexicographically smallest, duodigit multiple.
A C helper runs the searches in parallel with OpenMP (largest n
first, dynamic scheduling) and prints every d(n); Python sums them
exactly and formats the total to 13 significant digits.

Answer: 2.452767775565e20
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
int mask_idx[1024]; int nmask=0;
int trans[55][10]; int digits_of[55][10]; int ndig[55];
char **results;
int main(int argc,char**argv){
 int K=atoi(argv[1]);
 for(int m=0;m<1024;m++){int c=__builtin_popcount(m); if(c==1||c==2)mask_idx[m]=nmask++; else mask_idx[m]=-1;}
 // need masks list to compute trans: iterate again
 int masks[55]; int idx=0; for(int m=0;m<1024;m++){int c=__builtin_popcount(m); if(c==1||c==2)masks[idx++]=m;}
 for(int i=0;i<nmask;i++){
   int m=masks[i],c=__builtin_popcount(m); ndig[i]=0;
   for(int d=0;d<10;d++){int nm=m|(1<<d);trans[i][d]=mask_idx[nm]; if(c==2 && !(m&(1<<d))) continue; digits_of[i][ndig[i]++]=d;}
 }
 results=malloc((K+1)*sizeof(char*));
 int maxstates=55*(K+1);
 #pragma omp parallel
 {
   int *vis=calloc(maxstates,sizeof(int)); int *parent=malloc(maxstates*sizeof(int)); int *queue=malloc(maxstates*sizeof(int)); signed char *pdigit=malloc(maxstates); int *mul10=malloc((K+1)*sizeof(int));
   int token=1;
   #pragma omp for schedule(dynamic,20)
   for(int n=K;n>=1;n--){
     token++;
     mul10[0]=0; for(int r=1;r<n;r++){int v=mul10[r-1]+10; if(v>=n)v-=n; if(v>=n)v%=n; mul10[r]=v;}
     int qh=0,qt=0,found=-1;
     for(int d=1;d<=9;d++){
       int r=d%n; int mi=mask_idx[1<<d]; int state=mi*(K+1)+r;
       if(vis[state]==token) continue;
       vis[state]=token;parent[state]=-1;pdigit[state]=d;queue[qt++]=(r<<6)|mi;
       if(r==0){found=state;break;}
     }
     while(found<0 && qh<qt){
       int code=queue[qh++]; int r=code>>6; int mi=code&63; int base=mul10[r];
       for(int di=0;di<ndig[mi];di++){
         int d=digits_of[mi][di]; int nmi=trans[mi][d];
         int nr=base+d; if(nr>=n)nr-=n;
         int ns=nmi*(K+1)+nr;
         if(vis[ns]==token) continue;
         vis[ns]=token;parent[ns]=mi*(K+1)+r;pdigit[ns]=d;queue[qt++]=(nr<<6)|nmi;
         if(nr==0){found=ns;break;}
       }
     }
     char buf[128]; int len=0; for(int s=found;s!=-1;s=parent[s]) buf[len++]='0'+pdigit[s];
     char *res=malloc(len+1); for(int i=0;i<len;i++)res[i]=buf[len-1-i]; res[len]=0; results[n]=res;
   }
   free(vis);free(parent);free(queue);free(pdigit);free(mul10);
 }
 for(int n=1;n<=K;n++) puts(results[n]);
 return 0;
}
"""


def _run(args):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O3", "-fopenmp", "-o", exe, src, "-lm"],
                       check=True)
        env = dict(os.environ)
        env.setdefault("OMP_NUM_THREADS", "4")
        out = subprocess.run([exe] + [str(a) for a in args],
                             capture_output=True, text=True, check=True, env=env)
    return out.stdout.strip()


def _format_scientific(total):
    s = str(total)
    exponent = len(s) - 1
    digits = s[:14].ljust(14, "0")
    mantissa_digits = int(digits[:13])
    if digits[13] >= "5":
        mantissa_digits += 1
        if mantissa_digits >= 10**13:
            mantissa_digits //= 10
            exponent += 1
    mantissa = f"{mantissa_digits // 10**12}.{mantissa_digits % 10**12:012d}"
    return f"{mantissa}e{exponent}"


def solve():
    values = [int(x) for x in _run([50000]).split()]
    assert sum(values[:110]) == 11047
    assert sum(values[:150]) == 53312
    assert sum(values[:500]) == 29570988
    return _format_scientific(sum(values))


if __name__ == "__main__":
    print(solve())

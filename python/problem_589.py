"""Problem 589: Expected duration of the Poohsticks marathon, summed over stick speeds.
https://projecteuler.net/problem=589
Approach: After each emergence the state is described by which stick leads in
completed passages (or neither) and how long until the other stick emerges.
That gives a linear system for the expected remaining time for each pair of
speed bounds, solved by Gaussian elimination in a small compiled helper.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double expected(int m,int n){
 int u=n+5,v=m+5,q=m-n+1,R=m+4,N=2*R+2;
 static _Thread_local double A[220][221];
 for(int i=0;i<N;i++) for(int j=0;j<=N;j++) A[i][j]=0;
 for(int r=1;r<=R;r++){
   for(int phase=0;phase<2;phase++){
     int row=phase?R+r-1:r-1;
     A[row][row]=1;
     for(int t=u;t<=v;t++){
       if(t<r){ if(phase==0) A[row][R+(r-t)-1]-=1.0/q; A[row][N]+=(double)t/q; }
       else if(t>r){ if(phase==0) A[row][R+(t-r)-1]-=1.0/q; else A[row][(t-r)-1]-=1.0/q; A[row][N]+=(double)r/q; }
       else { A[row][2*R+phase]-=1.0/q; A[row][N]+=(double)r/q; }
     }
   }
 }
 double Emin=u;
 for(int j=1;j<q;j++) Emin+=(double)j*j/q/q;
 int s0=2*R,s1=2*R+1;
 A[s0][s0]=1-1.0/q; A[s0][N]=Emin;
 for(int d=1;d<q;d++) A[s0][R+d-1]-=2.0*(q-d)/q/q;
 A[s1][s1]=1-1.0/q; A[s1][N]=Emin;
 for(int d=1;d<q;d++) A[s1][d-1]-=(double)(q-d)/q/q;
 for(int col=0,row=0;col<N&&row<N;col++,row++){
   int piv=row; double best=fabs(A[piv][col]);
   for(int i=row+1;i<N;i++){double val=fabs(A[i][col]); if(val>best){best=val;piv=i;}}
   if(piv!=row) for(int j=col;j<=N;j++){double tmp=A[row][j];A[row][j]=A[piv][j];A[piv][j]=tmp;}
   double div=A[row][col];
   for(int i=row+1;i<N;i++){
     double factor=A[i][col]/div;
     if(factor==0) continue;
     for(int j=col;j<=N;j++) A[i][j]-=factor*A[row][j];
   }
 }
 static _Thread_local double x[220];
 for(int i=N-1;i>=0;i--){
   double s=A[i][N];
   for(int j=i+1;j<N;j++) s-=A[i][j]*x[j];
   x[i]=s/A[i][i];
 }
 double Emin0=n;
 for(int j=1;j<q;j++) Emin0+=(double)j*j/q/q;
 double total=Emin0+x[s0]/q;
 for(int d=1;d<q;d++) total+=2.0*(q-d)/q/q*x[R+d-1];
 return total;
}
int main(int argc,char**argv){
 int K=argc>1?atoi(argv[1]):100;
 double sum=0;
 #pragma omp parallel for reduction(+:sum) schedule(dynamic)
 for(int m=2;m<=K;m++) for(int n=1;n<m;n++) sum+=expected(m,n);
 printf("%.10f\n",sum);
 return 0;
}
"""


def solve(limit=100):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "poohsticks.c")
        binary = os.path.join(tmp, "poohsticks")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source, "-lm"],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output([binary, str(limit)], text=True, env=env)
    return f"{float(output):.2f}"


if __name__ == "__main__":
    print(solve())

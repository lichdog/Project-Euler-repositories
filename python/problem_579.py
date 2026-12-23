"""Problem 579: Sum of lattice-point counts of lattice cubes in a 5000-box, modulo 10^9.
https://projecteuler.net/problem=579
Approach: A cube with edge vectors forming the columns of M has side s with
M^T M = s^2 I and s^3 + (s+1)G + 1 lattice points, where G is the sum of the
column gcds; its translations are counted from the row L1 norms of M.
Rotation frames are parametrised by primitive integer quaternions: for
Q = a^2+b^2+c^2+d^2 the quadratic matrix A satisfies A^T A = Q^2 I, and every
frame is t*A/h for h = gcd(Q, gcd of A's entries), which is at most 4.
Even signed permutations of the quaternion preserve the row norms and column
gcds, so only canonical representatives w >= x >= y >= |z| are enumerated,
weighted by orbit size; the sum over t is accumulated modulo 24*10^9 and
divided by the 24 rotation frames per cube. A compiled helper enumerates.
"""
import os
import subprocess
import tempfile

C_CODE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int igcd(int a,int b){a=abs(a);b=abs(b);while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
 int n=atoi(argv[1]);
 const long long MOD=24000000000LL;
 int Qmax=4*n;
 int wmax=(int)sqrt((double)Qmax);
 long long total=0;
 #pragma omp parallel for reduction(+:total) schedule(dynamic,1)
 for(int w=0;w<=wmax;w++){
  int xmax=(int)sqrt((double)(Qmax-w*w)); if(xmax>w)xmax=w;
  for(int x=0;x<=xmax;x++){
   int ymax=(int)sqrt((double)(Qmax-w*w-x*x)); if(ymax>x)ymax=x;
   for(int y=0;y<=ymax;y++){
    int zmax=(int)sqrt((double)(Qmax-w*w-x*x-y*y)); if(zmax>y)zmax=y;
    int zlo=(w>x && x>y && y>0)?-(y-1):0;
    for(int z=zlo;z<=zmax;z++){
     if(igcd(igcd(w,x),igcd(y,z))!=1)continue;
     int Q=w*w+x*x+y*y+z*z;
     if(Q==0)continue;
     int a=w,b=x,c=y,d=z;
     int A[3][3]={
       {a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)},
       {2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)},
       {2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d}};
     int gA=0;
     for(int i=0;i<3;i++)for(int j=0;j<3;j++)gA=igcd(gA,A[i][j]);
     int h=igcd(Q,gA);
     int Qp=Q/h;
     if(Qp>n)continue;
     int E[3],Emax=0;
     for(int i=0;i<3;i++){E[i]=(abs(A[i][0])+abs(A[i][1])+abs(A[i][2]))/h;if(E[i]>Emax)Emax=E[i];}
     if(Emax>n)continue;
     int G=0;
     for(int j=0;j<3;j++)G+=igcd(igcd(A[0][j],A[1][j]),A[2][j]);
     G/=h;
     int tmax=n/Emax;
     // orbit multiplier
     int vals[4]={w,x,y,abs(z)};
     int mult[4]={1,1,1,1}; int distinct=0; int zeros=0;
     for(int i=0;i<4;i++){
       if(vals[i]==0)zeros++;
       int seen=0;
       for(int j=0;j<i;j++)if(vals[j]==vals[i])seen=1;
       if(!seen)distinct++;
     }
     // multiplicities
     int denom=1;
     for(int i=0;i<4;i++){
       int cnt=0; for(int j=0;j<4;j++)if(vals[j]==vals[i])cnt++;
       // count each distinct once: only if first occurrence
       int first=1; for(int j=0;j<i;j++)if(vals[j]==vals[i])first=0;
       if(first){int f=1;for(int k=2;k<=cnt;k++)f*=k;denom*=f;}
     }
     int assignments=24/denom;
     int signs=1<<(4-zeros);
     int multiplier=assignments*signs/2;
     if(distinct==4 && zeros==0)multiplier/=2;
     long long contrib=0;
     for(int t=1;t<=tmax;t++){
       long long trans=1;
       for(int i=0;i<3;i++)trans*=n-t*E[i]+1;
       long long s=(long long)Qp*t;
       long long L=s*s*s+(s+1)*(G*t)+1;
       contrib=(contrib+(trans%MOD)*(L%MOD))%MOD;
     }
     total=(total+contrib*multiplier)%MOD;
    }
   }
  }
 }
 printf("%lld\n",(total/24)%1000000000LL);
 return 0;
}
'''


def solve(limit=5000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "cubes.c")
        binary = os.path.join(tmp, "cubes")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source, "-lm"],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output([binary, str(limit)], text=True, env=env)
    return int(output)


if __name__ == "__main__":
    print(solve())

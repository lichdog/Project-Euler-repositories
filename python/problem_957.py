"""Problem 957: Maximum blue points after 16 days from 3 red and 2 blue points.
Approach: Normalise the red triangle projectively. A blue point is then
described by logarithmic coordinates (a,b), and the three families of lines
through red points give coordinate value sets A, B, D (for a, b and a-b).
For a generic initial pair of blue points these sets start as
A={(0,0),(1,0)}, B={(0,0),(0,1)}, D={(0,0),(1,-1)} in Z^2 and evolve by
A:=B+D, B:=A-D, D:=A-B (Minkowski sums/differences), since a new blue point
lies on two of the three families of lines. Every blue point in any
configuration arises from a finite derivation by such line intersections,
hence is a specialisation of one of the formal generic points, so the generic
configuration is maximal. Each of A, B, D remains a lattice hexagon
{(x,y): x in Ix, y in Iy, x+y in Is} with intervals evolving by Minkowski
addition/subtraction. Blue points after the next day are pairs (a,b)
satisfying at least two of a in A, b in B, a-b in D, so with
T=#{(p,q): p in A, q in B, p-q in D} the count is
|A||B|+|B||D|+|A||D|-2T. The embedded C++ helper iterates the hexagons to
day 15 and evaluates T by summing over the first coordinates of p and q,
counting the second-coordinate pairs in intervals with difference in a given
interval in O(1) by an arithmetic-series formula.
Answer: 234897386493229284
Link: https://projecteuler.net/problem=957
"""
import os
import subprocess
import tempfile

_CPP = r'''
#include <bits/stdc++.h>
using namespace std;
struct Interval{ long long lo,hi; };
struct Hex{ Interval x,y,s; };
Interval addI(Interval a,Interval b){return {a.lo+b.lo,a.hi+b.hi};}
Interval subI(Interval a,Interval b){return {a.lo-b.hi,a.hi-b.lo};}
Hex addH(const Hex& a,const Hex& b){return {addI(a.x,b.x),addI(a.y,b.y),addI(a.s,b.s)};}
Hex subH(const Hex& a,const Hex& b){return {subI(a.x,b.x),subI(a.y,b.y),subI(a.s,b.s)};}
long long hexSize(const Hex& h){
 __int128 total=0;
 for(long long x=h.x.lo;x<=h.x.hi;x++){
   long long lo=max(h.y.lo,h.s.lo-x), hi=min(h.y.hi,h.s.hi-x);
   if(hi>=lo) total+=hi-lo+1;
 }
 return (long long)total;
}
// count pairs (p,q), p in I, q in J, p-q <= X
static inline long long countLe(long long i1,long long i2,long long j1,long long j2,long long X){
 long long lenI=i2-i1+1;
 long long total=0;
 // q where q+X < i1 : 0 ; i1-X <= q <= i2-X : q+X-i1+1 ; q>i2-X: lenI
 long long midLo=max(j1,i1-X), midHi=min(j2,i2-X);
 if(midHi>=midLo){
   long long cnt=midHi-midLo+1;
   long long first=midLo+X-i1+1, last=midHi+X-i1+1;
   total += cnt*(first+last)/2;
 }
 long long hiLo=max(j1,i2-X+1);
 if(j2>=hiLo) total += (j2-hiLo+1)*lenI;
 return total;
}
__int128 countT(const Hex& A,const Hex& B,const Hex& D){
 // precompute p2 interval per p1, q2 per q1, R per d1
 int aw=(int)(A.x.hi-A.x.lo+1), bw=(int)(B.x.hi-B.x.lo+1), dw=(int)(D.x.hi-D.x.lo+1);
 vector<long long> pLo(aw),pHi(aw),qLo(bw),qHi(bw),rLo(dw),rHi(dw);
 for(int i=0;i<aw;i++){long long p1=A.x.lo+i;pLo[i]=max(A.y.lo,A.s.lo-p1);pHi[i]=min(A.y.hi,A.s.hi-p1);}
 for(int i=0;i<bw;i++){long long q1=B.x.lo+i;qLo[i]=max(B.y.lo,B.s.lo-q1);qHi[i]=min(B.y.hi,B.s.hi-q1);}
 for(int i=0;i<dw;i++){long long d1=D.x.lo+i;rLo[i]=max(D.y.lo,D.s.lo-d1);rHi[i]=min(D.y.hi,D.s.hi-d1);}
 __int128 total=0;
 for(int i=0;i<aw;i++){
   if(pHi[i]<pLo[i]) continue;
   long long p1=A.x.lo+i;
   long long q1lo=max(B.x.lo,p1-D.x.hi), q1hi=min(B.x.hi,p1-D.x.lo);
   for(long long q1=q1lo;q1<=q1hi;q1++){
     int j=(int)(q1-B.x.lo);
     if(qHi[j]<qLo[j]) continue;
     long long d1=p1-q1; int di=(int)(d1-D.x.lo);
     if(rHi[di]<rLo[di]) continue;
     total += countLe(pLo[i],pHi[i],qLo[j],qHi[j],rHi[di])
            - countLe(pLo[i],pHi[i],qLo[j],qHi[j],rLo[di]-1);
   }
 }
 return total;
}
string toString(__int128 v){
 if(v==0)return "0"; bool neg=v<0; if(neg)v=-v; string s;
 while(v){int digit=(int)(v%10);s.push_back('0'+digit);v/=10;}
 if(neg)s.push_back('-'); reverse(s.begin(),s.end()); return s;
}
int main(){
 Hex A{{0,1},{0,0},{0,1}};
 Hex B{{0,0},{0,1},{0,1}};
 Hex D{{0,1},{-1,0},{0,0}};
 for(int n=0;n<=15;n++){
   long long sa=hexSize(A),sb=hexSize(B),sd=hexSize(D);
   if(n<=7 || n==15){
     __int128 T=countT(A,B,D);
     __int128 g=(__int128)sa*sb+(__int128)sb*sd+(__int128)sa*sd-2*T;
     cout<<"g("<<n+1<<")="<<toString(g)<<" T="<<toString(T)<<"\n";
   }
   Hex A2=addH(B,D), B2=subH(A,D), D2=subH(A,B);
   A=A2;B=B2;D=D2;
 }
 return 0;
}'''


def _run():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.cpp")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(_CPP)
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, src],
                       check=True, capture_output=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
        values = {}
        for line in out.stdout.splitlines():
            # lines look like g(16)=... T=...
            lhs, rest = line.split("=", 1)
            day = int(lhs[2:-1])
            values[day] = int(rest.split()[0])
        return values


def solve():
    values = _run()
    assert values[1] == 8 and values[2] == 28
    return values[16]


if __name__ == "__main__":
    print(solve())

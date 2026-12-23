"""Count remarkable triangles with inradius at most 10^6.

https://projecteuler.net/problem=883

Approach: use Eisenstein integers for the triangular lattice,
zeta = exp(i*pi/3).  Translate so the incentre is the origin.
Apart from the equilateral case there is a unique 60-degree
vertex A; let B, C be the other vertices in anticlockwise
order, and let the side lengths opposite A, B, C be proportional
to p', q', s' in lowest terms, so p'^2 = q'^2+s'^2-q's' and
gcd(q',s')=1.  Writing u=B-A, v=C-A gives v=(q'/s')*zeta*u,
hence u=s'*u0 and v=q'*zeta*u0 for an Eisenstein integer u0.
The inradius is rho = |u0|*sqrt(3)*q's'/(2(p'+q'+s')), and
the vector from A to the incentre is
  AO = q's'/(p'+q'+s') * (1+zeta) * u0.
Put T=q'+s'-p'; then (p'+q'+s')*T=3q's', so with tau=1+zeta,
AO = T*tau*u0/3 and rho = T*|u0|/(2*sqrt(3)).  Since tau is
prime in the Eisenstein integers with tau^2 associate to 3,
AO is a lattice point iff 3 | T*tau*u0: if 3|T this is
automatic, and if 3 does not divide T it forces u0=tau*w.
Thus rho=T*|w|/2 in the latter case and rho=T*|u0|/(2*sqrt(3))
in the former.
Now (3q'-2T)(3s'-2T)=T^2.  Writing the two factors as
g*x^2 and g*y^2 with gcd(x,y)=1 (so T=gxy) gives
q'=gx(x+2y)/3, s'=gy(y+2x)/3; coprimality of q',s' forces
either g=1 with x=y (mod 3), or g=3 without that congruence.
Counting ordered coprime factor pairs xy=t (there are
2^omega(t) of them) therefore reduces the count, for inradius
bound R, to
  sum_{t=1 (mod 3)} 2^omega(t) * N(2R/t)
  + sum_{t!=1 (mod 3)} 2^omega(t) * N(2R/(sqrt(3)*t))
  - (2/3) N(2R),
where N(X) counts nonzero Eisenstein integers of modulus at
most X, and the last term corrects the threefold counting of
equilateral triangles (q'=s'=1).  An embedded C helper sieves
omega(t), counts Eisenstein points by norm (precomputed norm
frequencies for small norms, direct quadratic counting for
large ones), and evaluates the sum.  Checks: T(0.5)=2,
T(2)=44, T(10)=1302.

Answer: 14854003484704
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long long i64;
typedef __int128 i128;
static i64 isqrt_i64(i64 x){
    i64 r=sqrt((double)x);
    while((i128)(r+1)*(r+1)<=x)r++;
    while((i128)r*r>x)r--;
    return r;
}
/* count nonzero (m,n) with m^2+mn+n^2<=L */
static i64 NE_direct(i64 L){
    if(L<1)return 0;
    i64 total=0;
    i64 mmax=isqrt_i64(4*L/3)+1;
    for(i64 m=-mmax;m<=mmax;m++){
        i64 disc=4*L-3*m*m;
        if(disc<0)continue;
        i64 sd=isqrt_i64(disc);
        i64 lo=-m-sd, hi=-m+sd;
        i64 nlo = lo>=0 ? (lo+1)/2 : lo/2;
        i64 nhi = hi>=0 ? hi/2 : (hi-1)/2;
        if(nhi>=nlo)total+=nhi-nlo+1;
    }
    return total-1;
}
int main(int argc,char**argv){
    i64 R2=atoll(argv[1]); /* 4R^2 */
    i64 tmax1=isqrt_i64(R2);
    i64 tmax2=isqrt_i64(R2/3);
    int TMAX=(int)tmax1;
    unsigned char *omega=calloc(TMAX+1,1);
    unsigned char *iscomp=calloc(TMAX+1,1);
    for(int p=2;p<=TMAX;p++)if(!iscomp[p]){
        if((i64)p*p<=TMAX)for(i64 q=(i64)p*p;q<=TMAX;q+=p)iscomp[q]=1;
        for(int q=p;q<=TMAX;q+=p)omega[q]++;
    }
    i64 Lpre=R2<4000000LL?R2:4000000LL;
    int *freq=calloc(Lpre+1,sizeof(int));
    i64 mmax=isqrt_i64(4*Lpre/3)+1;
    for(i64 m=-mmax;m<=mmax;m++)
        for(i64 n=-mmax;n<=mmax;n++){
            i64 norm=m*m+m*n+n*n;
            if(norm>=1&&norm<=Lpre)freq[norm]++;
        }
    i64 *pref=malloc((Lpre+1)*sizeof(i64)); pref[0]=0;
    for(i64 i=1;i<=Lpre;i++)pref[i]=pref[i-1]+freq[i];
    i128 total=0;
    for(i64 t=1;t<=tmax1;t++){
        if(t%3!=1)continue;
        i64 L=R2/(t*t);
        i64 ne=(L<=Lpre)?pref[L]:NE_direct(L);
        total+=(i128)(1LL<<omega[t])*ne;
    }
    for(i64 t=1;t<=tmax2;t++){
        if(t%3==1)continue;
        i64 L=R2/(3*t*t);
        i64 ne=(L<=Lpre)?pref[L]:NE_direct(L);
        total+=(i128)(1LL<<omega[t])*ne;
    }
    i64 ne2R=(R2<=Lpre)?pref[R2]:NE_direct(R2);
    total-=(i128)2*ne2R/3;
    char buf[64];int pos=63;buf[pos]=0;i128 v=total;
    if(v==0)buf[--pos]='0';
    while(v>0){buf[--pos]='0'+(int)(v%10);v/=10;}
    printf("%s\n",buf+pos);
    return 0;
}
"""


def _count(exe, r2):
    out = subprocess.run([exe, str(r2)], check=True, capture_output=True,
                         text=True, timeout=3600)
    return int(out.stdout.strip())


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src, "-lm"],
                       check=True, capture_output=True, timeout=300)
        assert _count(exe, 1) == 2          # R = 0.5
        assert _count(exe, 16) == 44        # R = 2
        assert _count(exe, 400) == 1302     # R = 10
        return _count(exe, 4 * 10 ** 12)    # R = 10^6


if __name__ == "__main__":
    print(solve())

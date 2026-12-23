"""Binary Grid Colouring.

g(7^7)+g(8^8) modulo 1,000,000,007, where g(n) counts n x n binary
matrices with exactly two black cells in every row and column, up to
the symmetries of the square.

Approach: Burnside's lemma,
    g(n) = (I + T + 2R + 2V + 2D)/8,
for the fixed-point counts of the identity, half-turn, quarter-turn,
side reflection and diagonal reflection.  Each count comes from a
generating function: I from exp(-x/2)/sqrt(1-x) for 2-regular
bipartite graphs; D from symmetric matrices, whose components are
cycles and loop-ended paths; V is n!/2^(n/2) for even n and 0 for odd
n; T from pairing cycles of the bipartite graph under the half-turn,
giving e^{-z}/sqrt(1-4z) (with an extra factor 2z/(1-4z) for odd n);
R from an m x m matrix B (n=2m) with row_i(B)+col_i(B)=2, whose
components are loops and oriented cycles, giving
e^{-x^2/2}/sqrt(1-2x), and R=0 for odd n.  All series are evaluated
by O(n) recurrences in C.  This reproduces g(4)=20, g(7)=390816 and
g(8)=23462347.

Answer: 602756858
https://projecteuler.net/problem=741
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static const ll INV2 = 500000004LL;
static ll modpow(ll a, ll e){ ll r=1; a%=MOD; while(e){ if(e&1)r=r*a%MOD; a=a*a%MOD; e>>=1;} return r; }
static ll norm(ll x){ x%=MOD; return x<0?x+MOD:x; }
static ll g_of(ll n){
    /* I = f(n), D = diagonal fixed count, factorial */
    ll f_prev=1, f_cur=0;                 /* f(0), f(1) */
    ll D_m3=0, D_m2=0, D_m1=1, D_cur=0;   /* for i=1: D(-2),D(-1),D(0),D(1) */
    if(n==0){ f_cur=1; D_cur=1; }
    ll fact=1;
    for(ll i=1;i<n;i++){
        ll f_next = (i+1)%MOD * ( (i%MOD)*f_cur%MOD
                    + INV2*(i%MOD)%MOD*(i%MOD)%MOD*f_prev ) % MOD;
        f_prev=f_cur; f_cur=f_next;
        ll D_next = (2*(i%MOD)%MOD*D_cur)%MOD;
        D_next = norm(D_next - (i-2)%MOD*(i%MOD)%MOD*D_m1);
        D_next = norm(D_next - INV2*(i%MOD)%MOD*norm(i-1)%MOD*norm(i-2)%MOD*D_m3);
        D_m3=D_m2; D_m2=D_m1; D_m1=D_cur; D_cur=D_next;
    }
    for(ll i=2;i<=n;i++) fact=fact*(i%MOD)%MOD;
    ll I=f_cur, D=D_cur;
    ll m=n/2;
    /* Taux_m = (m!^2) [z^m] e^{-z}/sqrt(1-4z) */
    ll Tprev=1, Tcur=1;
    for(ll i=1;i<m;i++){
        ll Tnext=(i+1)%MOD*( ((4*i+1)%MOD)*Tcur%MOD
                 + 4*(i%MOD)%MOD*(i%MOD)%MOD*Tprev )%MOD;
        Tprev=Tcur; Tcur=Tnext;
    }
    /* R_m = m! [x^m] e^{-x^2/2}/sqrt(1-2x) */
    ll R_m2=0, R_m1=1, Rcur=1;            /* i=1: R(-1),R(0),R(1) */
    for(ll i=1;i<m;i++){
        ll Rnext=(2*i+1)%MOD*Rcur%MOD;
        Rnext=norm(Rnext - (i%MOD)*R_m1);
        Rnext=norm(Rnext + 2*(i%MOD)%MOD*norm(i-1)%MOD*R_m2);
        R_m2=R_m1; R_m1=Rcur; Rcur=Rnext;
    }
    ll factm=1;
    for(ll i=2;i<=m;i++) factm=factm*(i%MOD)%MOD;
    ll T,R,V;
    if(n%2==0){
        T=Tcur; R=Rcur;
        V=fact*modpow(modpow(2,m),MOD-2)%MOD;
    }else{
        /* h_m = [z^m] 2z/(1-4z) * e^{-z}/sqrt(1-4z);
           e_j = [z^j] e^{-z}/sqrt(1-4z), h_j = 4 h_{j-1} + 2 e_{j-1} */
        ll e_prev=1, e_cur=1, h=2;        /* e_0,e_1,h_1 */
        for(ll mm=2;mm<=m;mm++){
            h=(4*h+2*e_cur)%MOD;
            ll e_next=((4*(mm-1)+1)%MOD*e_cur+4*e_prev)%MOD*modpow(mm,MOD-2)%MOD;
            e_prev=e_cur; e_cur=e_next;
        }
        if(m==0) h=0;
        T=factm*factm%MOD*h%MOD;
        R=0; V=0;
    }
    ll g=norm(I+T+2*R+2*V+2*D);
    return g*modpow(8,MOD-2)%MOD;
}
int main(void){
    if(g_of(4)!=20) return 1;
    if(g_of(7)!=390816) return 1;
    if(g_of(8)!=23462347) return 1;
    ll ans=(g_of(823543)+g_of(16777216))%MOD;
    printf("%lld\n", ans);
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

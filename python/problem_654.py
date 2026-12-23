"""Problem 654: Tuples with neighbouring sums at most 5000, length 10^12.
https://projecteuler.net/problem=654
Approach: The count by last entry evolves by reversed prefix sums, so the
sequence in the tuple length satisfies a linear recurrence of order 4999.
A compiled helper generates initial terms by that DP, finds the recurrence
with Berlekamp-Massey modulo 1,000,000,007, and extracts the 10^12-th term
from the rational generating function by the Bostan-Mori algorithm, using
three NTT primes and CRT for polynomial multiplication modulo 1,000,000,007.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll MOD = 1000000007LL;

ll modpow_ll(ll a, ll e, ll mod){
    ll r = 1;
    while(e){
        if(e & 1) r = (__int128)r * a % mod;
        a = (__int128)a * a % mod;
        e >>= 1;
    }
    return r;
}

void ntt(vector<int> & a, bool invert, int mod, int g){
    int n = (int)a.size();
    for(int i = 1, j = 0; i < n; i++){
        int bit = n >> 1;
        for(; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if(i < j) swap(a[i], a[j]);
    }
    for(int len = 2; len <= n; len <<= 1){
        int wlen = (int)modpow_ll(g, (mod - 1) / len, mod);
        if(invert) wlen = (int)modpow_ll(wlen, mod - 2, mod);
        for(int i = 0; i < n; i += len){
            ll w = 1;
            for(int j = 0; j < len / 2; j++){
                int u = a[i + j];
                int v = (int)(a[i + j + len / 2] * w % mod);
                a[i + j] = u + v < mod ? u + v : u + v - mod;
                a[i + j + len / 2] = u - v >= 0 ? u - v : u - v + mod;
                w = w * wlen % mod;
            }
        }
    }
    if(invert){
        ll n_inv = modpow_ll(n, mod - 2, mod);
        for(int & x : a) x = (int)(x * n_inv % mod);
    }
}

vector<int> convolution_prime(const vector<int> & a, const vector<int> & b,
                              int mod, int g){
    int need = (int)a.size() + (int)b.size() - 1;
    int n = 1;
    while(n < need) n <<= 1;
    vector<int> fa(a.begin(), a.end()), fb(b.begin(), b.end());
    fa.resize(n); fb.resize(n);
    ntt(fa, false, mod, g);
    ntt(fb, false, mod, g);
    for(int i = 0; i < n; i++) fa[i] = (int)((ll)fa[i] * fb[i] % mod);
    ntt(fa, true, mod, g);
    fa.resize(need);
    return fa;
}

/* Product of polynomials with coefficients modulo MOD, via CRT. */
vector<int> multiply(const vector<int> & a, const vector<int> & b){
    if(a.empty() || b.empty()) return {};
    const int mods[3] = {998244353, 1004535809, 469762049};
    vector<int> res[3];
    for(int i = 0; i < 3; i++) res[i] = convolution_prime(a, b, mods[i], 3);
    ll m1 = mods[0], m2 = mods[1], m3 = mods[2];
    ll inv12 = modpow_ll(m1 % m2, m2 - 2, m2);
    ll inv123 = modpow_ll((__int128)(m1 % m3) * (m2 % m3) % m3, m3 - 2, m3);
    ll m1m2_mod = (__int128)(m1 % MOD) * (m2 % MOD) % MOD;
    vector<int> out(res[0].size());
    for(size_t i = 0; i < out.size(); i++){
        ll r1 = res[0][i], r2 = res[1][i], r3 = res[2][i];
        ll t1 = (r2 - r1) % m2; if(t1 < 0) t1 += m2;
        t1 = t1 * inv12 % m2;
        __int128 x12 = r1 + (__int128)m1 * t1;
        ll t2 = (r3 - (ll)(x12 % m3)) % m3; if(t2 < 0) t2 += m3;
        t2 = t2 * inv123 % m3;
        out[i] = (int)(((ll)(x12 % MOD) + m1m2_mod * t2) % MOD);
    }
    return out;
}

int main(int argc, char **argv){
    int n = atoi(argv[1]);
    ll m_target = atoll(argv[2]);
    int d = n - 1;
    int terms = 2 * d + 10;
    vector<int> s;
    s.reserve(terms);
    vector<int> v(d, 1), pref(d);
    for(int step = 0; step < terms; step++){
        ll sum = 0;
        for(int x : v){ sum += x; if(sum >= (1LL << 60)) sum %= MOD; }
        s.push_back((int)(sum % MOD));
        ll run = 0;
        for(int i = 0; i < d; i++){
            run += v[i];
            if(run >= MOD) run -= MOD;
            pref[i] = (int)run;
        }
        for(int i = 0; i < d; i++) v[i] = pref[d - 1 - i];
    }
    /* Berlekamp-Massey: s[t] = sum_{i=1..L} rec[i-1] s[t-i]. */
    vector<int> C(1, 1), B(1, 1);
    int L = 0, mm = 1;
    ll b = 1;
    for(int idx = 0; idx < terms; idx++){
        ll disc = s[idx];
        for(int i = 1; i <= L; i++) disc += (ll)C[i] * s[idx - i] % MOD;
        disc %= MOD;
        if(disc == 0){ mm++; continue; }
        vector<int> T = C;
        ll coef = disc * modpow_ll(b, MOD - 2, MOD) % MOD;
        if((int)C.size() < (int)B.size() + mm) C.resize(B.size() + mm, 0);
        for(size_t i = 0; i < B.size(); i++){
            C[i + mm] = (C[i + mm] - coef * B[i]) % MOD;
            if(C[i + mm] < 0) C[i + mm] += MOD;
        }
        if(2 * L <= idx){
            L = idx + 1 - L;
            B = T;
            b = disc;
            mm = 1;
        }else mm++;
    }
    vector<int> rec(L);
    for(int i = 0; i < L; i++) rec[i] = (MOD - C[i + 1]) % MOD;
    /* Generating function P/Q with Q = 1 - rec[0] x - ... . */
    vector<int> Q(L + 1), P(L, 0);
    Q[0] = 1;
    for(int i = 0; i < L; i++) Q[i + 1] = (MOD - rec[i]) % MOD;
    for(int k = 0; k < L; k++){
        ll val = s[k];
        for(int i = 1; i <= k; i++) val -= (ll)rec[i - 1] * s[k - i] % MOD;
        P[k] = (int)((val % MOD + MOD) % MOD);
    }
    ll idx = m_target - 1;   /* s[idx] = T(n, m_target) */
    while(idx > 0){
        vector<int> Qneg = Q;
        for(size_t i = 1; i < Qneg.size(); i += 2)
            Qneg[i] = (MOD - Qneg[i]) % MOD;
        vector<int> P2 = multiply(P, Qneg);
        vector<int> Q2 = multiply(Q, Qneg);
        vector<int> Pnew(L, 0), Qnew(L + 1, 0);
        for(int i = 0; i < L; i++){
            size_t j = 2 * (size_t)i + (idx & 1LL);
            if(j < P2.size()) Pnew[i] = P2[j];
        }
        for(int i = 0; i <= L; i++){
            size_t j = 2 * (size_t)i;
            if(j < Q2.size()) Qnew[i] = Q2[j];
        }
        P = Pnew;
        Q = Qnew;
        idx >>= 1;
    }
    ll answer = (ll)P[0] * modpow_ll(Q[0], MOD - 2, MOD) % MOD;
    printf("%lld\n", answer);
    return 0;
}
"""


def solve(n=5000, m=10**12):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "neighbourly.cpp")
        binary = os.path.join(tmp, "neighbourly")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(n), str(m)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())

"""Problem 660: Pandigital triangles with a 120-degree angle, bases 9 to 18.
https://projecteuler.net/problem=660
Approach: Sides a <= b < c with c^2 = a^2 + ab + b^2 are parametrised by
a, b = d(u^2-v^2), d(2uv+v^2) in some order and c = d(u^2+uv+v^2).
For each base and each possible triple of digit lengths, ratio bounds
restrict v/u to at most two narrow intervals for each u, the scale d is
then forced into a short range, and digit masks (precomputed in blocks of
four digits) test whether the three sides use every digit exactly once.
A compiled helper searches all bases and deduplicates solutions.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef __int128 i128;

static ll ipow_ll(ll base, int exp){
    ll r = 1;
    while(exp--) r *= base;
    return r;
}
static ll ceil_div(ll a, ll b){ return (a + b - 1) / b; }

int main(int argc, char **argv){
    int n_min = atoi(argv[1]);
    int n_max = atoi(argv[2]);
    set<tuple<int,ll,ll,ll>> solutions;
    for(int n = n_min; n <= n_max; n++){
        /* Digit masks for blocks of up to four digits. */
        int pow_n[5];
        pow_n[0] = 1;
        for(int i = 1; i <= 4; i++) pow_n[i] = pow_n[i-1] * n;
        vector<vector<int>> block_mask(5);
        for(int k = 1; k <= 4; k++){
            block_mask[k].assign(pow_n[k], -1);
            for(int x = 0; x < pow_n[k]; x++){
                int mask = 0, y = x;
                bool ok = true;
                for(int i = 0; i < k; i++){
                    int digit = y % n;
                    y /= n;
                    if(mask & (1 << digit)){ ok = false; break; }
                    mask |= 1 << digit;
                }
                if(ok) block_mask[k][x] = mask;
            }
        }
        auto digit_mask = [&](ll value, int length){
            int result = 0;
            int remaining = length;
            while(remaining > 0){
                int k = min(4, remaining);
                int chunk = (int)(value % pow_n[k]);
                value /= pow_n[k];
                int mask = block_mask[k][chunk];
                if(mask < 0 || (result & mask)) return -1;
                result |= mask;
                remaining -= k;
            }
            return result;
        };
        int full_mask = (1 << n) - 1;
        for(int la = 1; la <= n; la++)
        for(int lb = la; lb <= n; lb++){
            int lc = n - la - lb;
            if(lc < lb || lc < 1 || lb < lc - 1) continue;
            ll Alo = ipow_ll(n, la - 1), Ahi = ipow_ll(n, la);
            ll Blo = ipow_ll(n, lb - 1), Bhi = ipow_ll(n, lb);
            ll Clo = ipow_ll(n, lc - 1), Chi = ipow_ll(n, lc);
            ll u_max = Ahi / 2 + 1;
            u_max = min(u_max, (ll)sqrt((long double)(Chi - 1)) + 1);
            u_max = min(u_max, (ll)sqrt((long double)(Bhi - 1) / 0.866) + 1);
            for(ll u = 2; u <= u_max; u++){
                ll v_cross = (ll)(u * (sqrt(3.0L) - 1.0L) / 2.0L);
                /* v intervals from the ratio large/small bounds. */
                struct Interval{ ll lo, hi; };
                vector<Interval> intervals;
                auto s1 = [&](ll v){ return u * u - v * v; };
                auto s2 = [&](ll v){ return 2 * u * v + v * v; };
                /* Branch 1: v <= v_cross, small = s2, large = s1. */
                {
                    ll lo = 1, hi = min(u - 1, v_cross);
                    if(lo <= hi){
                        ll left = lo, right = hi, first = hi + 1;
                        while(left <= right){
                            ll mid = (left + right) / 2;
                            if((i128)s1(mid) * Alo <= (i128)(Bhi - 1) * s2(mid)){
                                first = mid; right = mid - 1;
                            }else left = mid + 1;
                        }
                        left = lo; right = hi;
                        ll last = lo - 1;
                        while(left <= right){
                            ll mid = (left + right) / 2;
                            if((i128)s1(mid) * (Ahi - 1) >= (i128)Blo * s2(mid)){
                                last = mid; left = mid + 1;
                            }else right = mid - 1;
                        }
                        if(first <= last) intervals.push_back({first, last});
                    }
                }
                /* Branch 2: v > v_cross, small = s1, large = s2. */
                {
                    ll lo = max(1LL, v_cross + 1), hi = u - 1;
                    if(lo <= hi){
                        ll left = lo, right = hi, first = hi + 1;
                        while(left <= right){
                            ll mid = (left + right) / 2;
                            if((i128)s2(mid) * (Ahi - 1) >= (i128)Blo * s1(mid)){
                                first = mid; right = mid - 1;
                            }else left = mid + 1;
                        }
                        left = lo; right = hi;
                        ll last = lo - 1;
                        while(left <= right){
                            ll mid = (left + right) / 2;
                            if((i128)s2(mid) * Alo <= (i128)(Bhi - 1) * s1(mid)){
                                last = mid; left = mid + 1;
                            }else right = mid - 1;
                        }
                        if(first <= last) intervals.push_back({first, last});
                    }
                }
                for(auto interval : intervals){
                    for(ll v = interval.lo; v <= interval.hi; v++){
                        ll side1 = s1(v), side2 = s2(v);
                        ll small = min(side1, side2), large = max(side1, side2);
                        ll c0 = u * u + u * v + v * v;
                        ll d_lo = max({ceil_div(Alo, small),
                                       ceil_div(Blo, large),
                                       ceil_div(Clo, c0)});
                        ll d_hi = min({(Ahi - 1) / small,
                                       (Bhi - 1) / large,
                                       (Chi - 1) / c0});
                        for(ll d = d_lo; d <= d_hi; d++){
                            ll a = d * small, b = d * large, c = d * c0;
                            int ma = digit_mask(a, la);
                            if(ma < 0) continue;
                            int mb = digit_mask(b, lb);
                            if(mb < 0 || (ma & mb)) continue;
                            int mc = digit_mask(c, lc);
                            if(mc < 0 || ((ma | mb) & mc)) continue;
                            if((ma | mb | mc) == full_mask)
                                solutions.insert({n, a, b, c});
                        }
                    }
                }
            }
        }
    }
    ll total = 0;
    for(auto &sol : solutions) total += get<3>(sol);
    printf("%lld\n", total);
    return 0;
}
"""


def solve(n_min=9, n_max=18):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "pandigital.cpp")
        binary = os.path.join(tmp, "pandigital")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output(
            [binary, str(n_min), str(n_max)], text=True
        )
    return int(output)


if __name__ == "__main__":
    print(solve())

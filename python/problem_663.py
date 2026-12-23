"""Problem 663: Sums of maximum subarray sums under tribonacci updates.
https://projecteuler.net/problem=663
Approach: Only the last 200,000 maximum-subarray values are summed, so the
first 10^7 point updates are applied directly to the array.  A 16-ary
segment tree over the resulting array (nodes storing sum and best prefix,
suffix and subarray sums) then supports each remaining point update and
root query in a few dozen merges.  A compiled helper does both phases.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll NEG = (ll)-4e18;
struct Node{
    ll sum, pref, suff, best;
};
static Node merge_node(const Node &a, const Node &b){
    Node r;
    r.sum = a.sum + b.sum;
    r.pref = max(a.pref, a.sum + b.pref);
    r.suff = max(b.suff, b.sum + a.suff);
    r.best = max({a.best, b.best, a.suff + b.pref});
    return r;
}
static Node leaf_node(ll v){ return {v, v, v, v}; }
static Node neutral_node(){ return {0, NEG, NEG, NEG}; }

int main(int argc, char **argv){
    ll n = atoll(argv[1]);
    ll start = atoll(argv[2]);   /* sum M_i for start < i <= end */
    ll end = atoll(argv[3]);
    vector<ll> a(n, 0);
    /* Tribonacci numbers modulo n, iterated in order. */
    ll t0 = 0, t1 = 0, t2 = 1 % n;   /* t_k, t_{k+1}, t_{k+2} for k = 0 */
    auto advance = [&](){
        ll t3 = (t0 + t1 + t2) % n;
        t0 = t1; t1 = t2; t2 = t3;
    };
    /* Step i uses t_{2i-2} and t_{2i-1}; maintain k = 2i-2. */
    vector<pair<ll,ll>> updates;
    updates.reserve(max(0LL, end - start));
    for(ll i = 1; i <= end; i++){
        ll pos = t0;
        ll val = t1;
        ll delta = 2 * val - n + 1;
        if(i <= start) a[pos] += delta;
        else updates.push_back({pos, delta});
        advance();
        advance();
    }
    const int FAN = 16;
    vector<vector<Node>> levels;
    vector<Node> level;
    for(ll base = 0; base < n; base += FAN){
        Node node = neutral_node();
        for(int j = 0; j < FAN && base + j < n; j++)
            node = merge_node(node, leaf_node(a[base + j]));
        level.push_back(node);
    }
    levels.push_back(level);
    while(levels.back().size() > 1){
        const vector<Node> &prev = levels.back();
        vector<Node> next;
        for(size_t base = 0; base < prev.size(); base += FAN){
            Node node = neutral_node();
            for(int j = 0; j < FAN && base + j < prev.size(); j++)
                node = merge_node(node, prev[base + j]);
            next.push_back(node);
        }
        levels.push_back(next);
    }
    ll total = 0;
    for(auto [pos, delta] : updates){
        a[pos] += delta;
        ll index = pos / FAN;
        ll base = index * FAN;
        Node node = neutral_node();
        for(int j = 0; j < FAN && base + j < n; j++)
            node = merge_node(node, leaf_node(a[base + j]));
        levels[0][index] = node;
        for(size_t lev = 1; lev < levels.size(); lev++){
            index /= FAN;
            ll child_base = index * FAN;
            Node merged = neutral_node();
            for(int j = 0; j < FAN && child_base + j < (ll)levels[lev-1].size(); j++)
                merged = merge_node(merged, levels[lev-1][child_base + j]);
            levels[lev][index] = merged;
        }
        total += levels.back()[0].best;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve(n=10_000_003, start=10_000_000, end=10_200_000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "subarrays.cpp")
        binary = os.path.join(tmp, "subarrays")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output(
            [binary, str(n), str(start), str(end)], text=True
        )
    return int(output)


if __name__ == "__main__":
    print(solve())

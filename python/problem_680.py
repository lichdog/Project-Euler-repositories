"""Problem 680: Weighted sum after 10^6 Fibonacci-indexed interval reversals of an array of length 10^18, modulo 10^9.
https://projecteuler.net/problem=680
Approach: The array always consists of arithmetic-progression segments with difference +1 or -1, so an implicit treap whose nodes are such segments (split/merge by length, lazy reversal) performs each reversal in logarithmic time; a final in-order walk sums i*A[i] segment by segment modulo 10^9 (dividing by 2 and 3 before reducing, since they are not invertible modulo 10^9). Implemented as an embedded C++ helper because 10^6 treap operations are too slow in Python.
"""
import subprocess
import tempfile
import os

CPP_SOURCE = r"""
#include <bits/stdc++.h>
using namespace std;

struct Node {
    long long len;   /* length of this segment */
    long long tot;   /* total length of subtree */
    long long base;  /* first value of the segment, in current orientation */
    int step;        /* +1 or -1 */
    unsigned pr;
    bool rev;
    int l, r;
};
static vector<Node> pool;  /* pool[0] is the null node */

static uint64_t rng_state = 88172645463325252ull;
static unsigned next_pr() {
    rng_state ^= rng_state << 13;
    rng_state ^= rng_state >> 7;
    rng_state ^= rng_state << 17;
    return (unsigned)(rng_state >> 32);
}
static int new_node(long long len, long long base, int step) {
    pool.push_back({len, len, base, step, next_pr(), false, 0, 0});
    return (int)pool.size() - 1;
}
static void upd(int t) {
    if (t) pool[t].tot = pool[t].len + pool[pool[t].l].tot + pool[pool[t].r].tot;
}
static void apply_rev(int t) {
    if (!t) return;
    Node &nd = pool[t];
    swap(nd.l, nd.r);
    nd.base += (long long)nd.step * (nd.len - 1);
    nd.step = -nd.step;
    nd.rev = !nd.rev;
}
static void push(int t) {
    if (t && pool[t].rev) {
        apply_rev(pool[t].l);
        apply_rev(pool[t].r);
        pool[t].rev = false;
    }
}
static int merge(int a, int b) {
    if (!a) return b;
    if (!b) return a;
    if (pool[a].pr < pool[b].pr) {
        push(a);
        pool[a].r = merge(pool[a].r, b);
        upd(a);
        return a;
    }
    push(b);
    pool[b].l = merge(a, pool[b].l);
    upd(b);
    return b;
}
/* Split into first k elements (L) and the rest (R). */
static void split(int t, long long k, int &L, int &R) {
    if (!t) { L = R = 0; return; }
    push(t);
    long long left = pool[pool[t].l].tot;
    if (k <= left) {
        split(pool[t].l, k, L, pool[t].l);
        R = t; upd(R);
    } else if (k >= left + pool[t].len) {
        split(pool[t].r, k - left - pool[t].len, pool[t].r, R);
        L = t; upd(L);
    } else {
        /* the cut falls inside this segment */
        long long left_len = k - left;
        int right_child = pool[t].r;
        int right_seg = new_node(pool[t].len - left_len,
                                 pool[t].base + (long long)pool[t].step * left_len,
                                 pool[t].step);
        pool[t].len = left_len;
        pool[t].r = 0;
        upd(t);
        L = t;
        R = merge(right_seg, right_child);
    }
}

int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    long long K = atoll(argv[2]);
    unsigned long long MOD = strtoull(argv[3], 0, 10);
    pool.reserve(2 * (size_t)K + 5);
    pool.push_back({0, 0, 0, 1, 0, false, 0, 0});
    int root = new_node(N, 0, 1);

    long long a = 1 % N, b = 1 % N;  /* F_{2j-1} mod N, F_{2j} mod N */
    for (long long j = 0; j < K; j++) {
        long long lo = min(a, b), hi = max(a, b);
        if (lo < hi) {
            int A, BC, B, C;
            split(root, lo, A, BC);
            split(BC, hi - lo + 1, B, C);
            apply_rev(B);
            root = merge(A, merge(B, C));
        }
        long long na = (a + b) % N;
        long long nb = (a + 2 * b) % N;
        a = na; b = nb;
    }

    /* In-order walk; segment starting at position P with values
       base + step*t contributes sum_t (P+t)(base+step*t), evaluated
       modulo MOD with the divisions by 2 and 3 in the triangular and
       square-pyramidal sums performed exactly before reducing. */
    auto mulmod = [&](unsigned long long x, unsigned long long y) {
        return (unsigned long long)((unsigned __int128)(x % MOD) * (y % MOD) % MOD);
    };
    unsigned long long total = 0;
    long long pos = 0;
    vector<pair<int, int>> stack;  /* (node, stage) */
    stack.push_back({root, 0});
    while (!stack.empty()) {
        auto [t, stage] = stack.back();
        stack.pop_back();
        if (!t) continue;
        if (stage == 0) {
            push(t);
            stack.push_back({pool[t].r, 0});
            stack.push_back({t, 1});
            stack.push_back({pool[t].l, 0});
        } else {
            unsigned long long L = pool[t].len, P = pos, base = pool[t].base;
            long long step = pool[t].step;
            unsigned long long term1 = mulmod(mulmod(P, base), L);
            long long coef = (long long)mulmod(P, 1) * step + (long long)(base % MOD);
            unsigned long long coef_mod = ((coef % (long long)MOD) + MOD) % MOD;
            unsigned long long a = L, b = L - 1;
            if (a % 2 == 0) a /= 2; else b /= 2;
            unsigned long long s1 = mulmod(a, b);
            unsigned long long x = L - 1, y = L, z = 2 * L - 1;
            for (unsigned long long d : {2ull, 3ull}) {
                if (x % d == 0) x /= d;
                else if (y % d == 0) y /= d;
                else z /= d;
            }
            unsigned long long s2 = mulmod(mulmod(x, y), z);
            unsigned long long seg = (term1 + mulmod(coef_mod, s1)) % MOD;
            if (step > 0) seg = (seg + s2) % MOD;
            else seg = (seg + MOD - s2) % MOD;
            total = (total + seg) % MOD;
            pos += pool[t].len;
        }
    }
    cout << total << "\n";
    return 0;
}
"""


def solve(n=10 ** 18, k=10 ** 6, mod=10 ** 9):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.cpp")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as fh:
            fh.write(CPP_SOURCE)
        subprocess.run(["g++", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe, str(n), str(k), str(mod)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

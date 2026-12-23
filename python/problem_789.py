"""Minimal pairing modulo a prime.

https://projecteuler.net/problem=789

Approach: compare an arbitrary pairing M with the inverse pairing I
(pairs {a, a^{-1}}, plus the special pair {1, -1}).  The symmetric
difference decomposes into alternating cycles.  Traversing a cycle,
an M-edge of cost c followed by an I-edge multiplies the current
vertex by 1/c in a suitable sense, so the M-costs on an ordinary
cycle have product 1 modulo p, while those on the cycle through the
special pair have product -1 modulo p.  The total cost is
(p - 1)/2 + sum(c - 1) over M-edges.  Splitting a composite cost into
its prime factors never increases sum(c - 1), so it suffices to
minimise sum(q - 1) over multisets of primes q whose product is
-1 modulo p; ordinary cycles then contribute 0 (all costs 1).

That optimisation is done by meet-in-the-middle in an embedded C
helper.  Since 2 is a primitive root modulo p, write each odd prime
q as 2^{d_q}; a multiset of odd primes together with e copies of 2
has product -1 exactly when the d_q sum plus e is (p - 1)/2 modulo
p - 1.  Multisets of the primes 3..13 and of the primes 17..261 with
weight sum(q - 1) at most 260 are enumerated (discrete logs by
baby-step giant-step), the second list is sorted, and a segment tree
answers, for each entry of the first list, the cheapest completion
from the second list plus copies of 2.  The minimum weight found is
239 < 260, so no lighter multiset exists.  It is attained uniquely,
by 2^7 * 3 * 5 * 11^4 * 13 * 17^4 * 19^2 * 23 * 53.

Finally this multiset is realised by an alternating cycle through
1 and -1 whose successive partial products and their inverses are
all distinct (checked in the code), with all remaining vertices
paired by inversion at cost 1.  Hence the optimal cost product is
the product of those primes.

Answer: 13431419535872807040
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static const ll P = 2000000011LL;
static const ll M = 2000000010LL;
static const int WMAX = 260;
static ll modpow(ll a, ll e) {
    ll r = 1;
    while (e) {
        if (e & 1) r = r * a % P;
        a = a * a % P;
        e >>= 1;
    }
    return r;
}
#define HSIZE 131072
static ll hkey[HSIZE];
static int hval[HSIZE];
static int hash_find(ll key) {
    int h = (int)(((unsigned long long)key * 11995408973635179863ULL) >> 47)
            & (HSIZE - 1);
    while (hkey[h] != -1) {
        if (hkey[h] == key) return hval[h];
        h = (h + 1) & (HSIZE - 1);
    }
    return -1;
}
static int dlog2(ll q) {
    int m = 44722;
    ll factor = modpow(modpow(2, m), P - 2);
    ll cur = q;
    for (int i = 0; i <= m; i++) {
        int j = hash_find(cur);
        if (j >= 0) {
            ll d = (ll)i * m + j;
            if (d < M && modpow(2, d) == q) return (int)d;
        }
        cur = cur * factor % P;
    }
    return -1;
}
typedef struct { int S; short w; int code; } Entry;
static Entry *list1, *list2;
static int n1 = 0, n2 = 0;
static int g1[5] = {3, 5, 7, 11, 13};
static int g1d[5];
static void enum1(int idx, int w, ll S, int code) {
    if (idx == 5) {
        list1[n1++] = (Entry){(int)S, (short)w, code};
        return;
    }
    int q = g1[idx];
    for (int e = 0; w + e * (q - 1) <= WMAX; e++)
        enum1(idx + 1, w + e * (q - 1), (S + (ll)e * g1d[idx]) % M,
              code | (e << (7 * idx)));
}
static int g2[100], g2d[100], ng2 = 0;
static void enum2(int idx, int w, ll S) {
    if (idx == ng2) {
        list2[n2] = (Entry){(int)S, (short)w, n2};
        n2++;
        return;
    }
    int q = g2[idx];
    for (int e = 0; w + e * (q - 1) <= WMAX; e++)
        enum2(idx + 1, w + e * (q - 1), (S + (ll)e * g2d[idx]) % M);
}
/* Reconstruct the exponent vector of the ord-th leaf of enum2. */
static int target_ord, leaf_counter, path_exp[100], found_exp[100];
static void enum2_recon(int idx, int w) {
    if (idx == ng2) {
        if (leaf_counter == target_ord)
            memcpy(found_exp, path_exp, sizeof(path_exp));
        leaf_counter++;
        return;
    }
    int q = g2[idx];
    for (int e = 0; w + e * (q - 1) <= WMAX; e++) {
        path_exp[idx] = e;
        enum2_recon(idx + 1, w + e * (q - 1));
    }
}
static int cmp_entry(const void *a, const void *b) {
    int x = ((Entry *)a)->S, y = ((Entry *)b)->S;
    return (x > y) - (x < y);
}
static ll *seg;
static int segn;
static void seg_build(void) {
    segn = 1;
    while (segn < n2) segn *= 2;
    seg = malloc(2 * segn * sizeof(ll));
    for (int i = 0; i < 2 * segn; i++) seg[i] = (ll)4e18;
    for (int i = 0; i < n2; i++) seg[segn + i] = (ll)list2[i].w - list2[i].S;
    for (int i = segn - 1; i > 0; i--)
        seg[i] = seg[2 * i] < seg[2 * i + 1] ? seg[2 * i] : seg[2 * i + 1];
}
static ll seg_query(int l, int r) {
    if (l > r) return (ll)4e18;
    l += segn; r += segn;
    ll res = (ll)4e18;
    while (l <= r) {
        if (l % 2 == 1) { if (seg[l] < res) res = seg[l]; l++; }
        if (r % 2 == 0) { if (seg[r] < res) res = seg[r]; r--; }
        l /= 2; r /= 2;
    }
    return res;
}
static int lower_bound_S(int v) {
    int lo = 0, hi = n2;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (list2[mid].S < v) lo = mid + 1; else hi = mid;
    }
    return lo;
}
static int upper_bound_S(int v) {
    int lo = 0, hi = n2;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (list2[mid].S <= v) lo = mid + 1; else hi = mid;
    }
    return lo - 1;
}
int main(void) {
    for (int i = 0; i < HSIZE; i++) hkey[i] = -1;
    ll cur = 1;
    for (int j = 0; j < 44722; j++) {
        int h = (int)(((unsigned long long)cur
                        * 11995408973635179863ULL) >> 47) & (HSIZE - 1);
        while (hkey[h] != -1) h = (h + 1) & (HSIZE - 1);
        hkey[h] = cur; hval[h] = j;
        cur = cur * 2 % P;
    }
    int primes[100], dlogs[100], np = 0;
    unsigned char comp[302] = {0};
    for (int i = 2; i <= WMAX + 1; i++) {
        if (comp[i]) continue;
        primes[np++] = i;
        if (i * i <= WMAX + 1)
            for (int j = i * i; j <= WMAX + 1; j += i) comp[j] = 1;
    }
    for (int i = 0; i < np; i++)
        if (primes[i] != 2) dlogs[i] = dlog2(primes[i]);
    for (int i = 0; i < 5; i++)
        for (int j = 0; j < np; j++)
            if (primes[j] == g1[i]) g1d[i] = dlogs[j];
    for (int i = 0; i < np; i++)
        if (primes[i] >= 17) {
            g2[ng2] = primes[i]; g2d[ng2] = dlogs[i]; ng2++;
        }
    list1 = malloc(6000000 * sizeof(Entry));
    list2 = malloc(2000000 * sizeof(Entry));
    enum1(0, 0, 0, 0);
    enum2(0, 0, 0);
    qsort(list2, n2, sizeof(Entry), cmp_entry);
    seg_build();
    ll target = M / 2;
    int best = 1000000;
    for (int i = 0; i < n1; i++) {
        if (list1[i].w >= best) continue;
        ll T = target - list1[i].S;
        if (T < 0) T += M;
        ll v = seg_query(lower_bound_S(T - WMAX > 0 ? (int)(T - WMAX) : 0),
                         upper_bound_S((int)T));
        if (v < (ll)3e18 && list1[i].w + v + T < best)
            best = (int)(list1[i].w + v + T);
        if (T < WMAX) {
            v = seg_query(lower_bound_S((int)(M + T - WMAX)), n2 - 1);
            if (v < (ll)3e18 && list1[i].w + v + T + M < best)
                best = (int)(list1[i].w + v + T + M);
        }
    }
    if (best >= WMAX) { printf("inconclusive\n"); return 1; }
    /* Recover a combination attaining best. */
    int best_code1 = -1, best_ord2 = -1;
    ll best_e2 = -1;
    for (int i = 0; i < n1 && best_code1 < 0; i++) {
        ll T = target - list1[i].S;
        if (T < 0) T += M;
        int ranges[2][2], nr = 0;
        ranges[nr][0] = lower_bound_S(T - WMAX > 0 ? (int)(T - WMAX) : 0);
        ranges[nr][1] = upper_bound_S((int)T);
        nr++;
        if (T < WMAX) {
            ranges[nr][0] = lower_bound_S((int)(M + T - WMAX));
            ranges[nr][1] = n2 - 1;
            nr++;
        }
        for (int ri = 0; ri < nr && best_code1 < 0; ri++)
            for (int j = ranges[ri][0]; j <= ranges[ri][1]; j++) {
                ll e2 = T - list2[j].S;
                if (e2 < 0) e2 += M;
                if (list1[i].w + list2[j].w + e2 == best) {
                    best_code1 = list1[i].code;
                    best_ord2 = list2[j].code;
                    best_e2 = e2;
                    break;
                }
            }
    }
    target_ord = best_ord2;
    leaf_counter = 0;
    memset(path_exp, 0, sizeof(path_exp));
    enum2_recon(0, 0);
    printf("%d %lld", best, best_e2);
    for (int i = 0; i < 5; i++)
        printf(" %d:%d", g1[i], (best_code1 >> (7 * i)) & 127);
    for (int i = 0; i < ng2; i++)
        if (found_exp[i]) printf(" %d:%d", g2[i], found_exp[i]);
    printf("\n");
    return 0;
}
"""


def optimal_prime_multiset():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "pairing.c")
        exe = os.path.join(td, "pairing")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe], capture_output=True, text=True, check=True
        ).stdout.split()
    weight, e2 = int(out[0]), int(out[1])
    factors = {2: e2}
    for token in out[2:]:
        q, e = token.split(":")
        if int(e):
            factors[int(q)] = int(e)
    return weight, factors


def solve() -> int:
    p = 2_000_000_011
    weight, factors = optimal_prime_multiset()
    primes = []
    for q in sorted(factors):
        primes.extend([q] * factors[q])
    assert sum(q - 1 for q in primes) == weight
    product = 1
    for q in primes:
        product *= q
    assert product % p == p - 1
    # Check the alternating-cycle realisation has distinct vertices.
    partial = 1
    vertices = [1]
    for q in primes:
        partial = partial * q % p
        vertices.append(partial)
        if partial != p - 1:
            vertices.append(pow(partial, -1, p))
    assert len(vertices) == len(set(vertices)) == 2 * len(primes)
    print(product)
    return product


if __name__ == "__main__":
    solve()

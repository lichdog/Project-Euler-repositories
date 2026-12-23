"""Problem 998: Sum of perimeters of integer-sided triangles whose minimum bounding square has integer side at most 10^6.
Approach: For a square orientation theta, the needed side is max over the three edges e of L_e*cos(dist(theta,beta_e)), where beta_e is the edge direction modulo pi/2 and dist is distance on that circle (at most pi/4). If the minimum s is an integer, it cannot be attained by a single edge (that would give s=L/sqrt(2)), so two edges sharing a vertex are active: each spans the square in one direction, with offset p_i=sqrt(L_i^2-s^2)<=s. If both span the same direction, the third side is |p_1-p_2| (same-side offsets; then rotating lowers both active edges, so s is not minimal) or p_1+p_2<=s (opposite offsets); integrality of the third side forces p_1,p_2 integers (write p_i^2=d*u_i^2 with d squarefree), i.e. Pythagorean triples sharing the leg s. If they span perpendicular directions, the shared vertex is a square corner, the third side squared is (s-p_1)^2+(s-p_2)^2, and its integrality again forces p_1,p_2 integers. Writing alpha_i=arctan(p_i/s), a smaller square exists iff theta can lie in both arcs where the active edges drop below s (and, in the corner case, also where the third edge does); for the opposite-offset case this is exactly alpha_1+alpha_2<pi/4, i.e. p_1*p_2+s(p_1+p_2)<s^2, and for the corner case with third side a>s it is the two exact inequalities s(s^2-p_i^2)-2*p_i*s*sqrt(a^2-s^2) <= (s-p_i)*L_i^2 (i=1,2), obtained by comparing the arc endpoints. So enumerate, in embedded C, all Pythagorean triples with longer leg s<=10^6 (plus p=0), pair triples sharing s, keep the two configurations passing these tests, and deduplicate by sorted side lengths.
Answer: 4439835458570
Link: https://projecteuler.net/problem=998
"""
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef long long ll;
typedef struct { int s; int p; int L; } Entry;
static int cmp_entry(const void *a, const void *b) {
    const Entry *x = a, *y = b;
    if (x->s != y->s) return x->s - y->s;
    return x->p - y->p;
}
static uint64_t *table;
static const size_t tsize = (size_t)1 << 22;
static int seen_insert(uint64_t key) {
    size_t h = (size_t)((key * 11400714819323198485ull) >> 42);
    while (1) {
        if (table[h] == 0) { table[h] = key; return 0; }
        if (table[h] == key) return 1;
        h = (h + 1) & (tsize - 1);
    }
}
static ll isqrt_ll(ll x) {
    ll r = (ll)sqrt((double)x);
    while ((r + 1) * (r + 1) <= x) r++;
    while (r * r > x) r--;
    return r;
}
static void add_triangle(ll L1, ll L2, ll a, ll *total) {
    ll sides[3] = {L1, L2, a};
    for (int q = 0; q < 3; q++)
        for (int r = q + 1; r < 3; r++)
            if (sides[q] > sides[r]) { ll t = sides[q]; sides[q] = sides[r]; sides[r] = t; }
    /* each side < 2^21 for s <= 10^6 */
    uint64_t key = ((uint64_t)sides[0] << 42) | ((uint64_t)sides[1] << 21) | (uint64_t)sides[2];
    if (!seen_insert(key)) *total += sides[0] + sides[1] + sides[2];
}
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    size_t cap = 2000000, cnt = 0;
    Entry *e = malloc(cap * sizeof(Entry));
    for (int s = 1; s <= N; s++) {
        if (cnt == cap) { cap *= 2; e = realloc(e, cap * sizeof(Entry)); }
        e[cnt++] = (Entry){s, 0, s};
    }
    for (int m = 2; (ll)m * m <= 2LL * N; m++) {
        for (int n = 1; n < m; n++) {
            if (((m - n) & 1) == 0) continue;
            int x = m, y = n;
            while (y) { int t = x % y; x = y; y = t; }
            if (x != 1) continue;
            int a = m * m - n * n, b = 2 * m * n, c = m * m + n * n;
            int s0 = a > b ? a : b, p0 = a > b ? b : a;
            for (int k = 1; k * s0 <= N; k++) {
                if (cnt == cap) { cap *= 2; e = realloc(e, cap * sizeof(Entry)); }
                e[cnt++] = (Entry){k * s0, k * p0, k * c};
            }
        }
    }
    qsort(e, cnt, sizeof(Entry), cmp_entry);
    table = calloc(tsize, sizeof(uint64_t));
    ll total = 0;
    size_t i = 0;
    while (i < cnt) {
        size_t j = i;
        while (j < cnt && e[j].s == e[i].s) j++;
        ll s = e[i].s;
        for (size_t u = i; u < j; u++) {
            for (size_t v = u; v < j; v++) {
                ll p1 = e[u].p, p2 = e[v].p, L1 = e[u].L, L2 = e[v].L;
                ll a = p1 + p2;  /* opposite-offset configuration */
                if (a > 0 && a <= s && p1 * p2 + s * a >= s * s)
                    add_triangle(L1, L2, a, &total);
                ll u1 = s - p1, u2 = s - p2;  /* corner configuration */
                ll a2 = u1 * u1 + u2 * u2, aa = isqrt_ll(a2);
                if (aa > 0 && aa * aa == a2) {
                    int ok = 0;
                    if (p1 * p2 + s * (p1 + p2) >= s * s) {
                        ok = 1;
                    } else if (aa > s) {
                        ll D = aa * aa - s * s;
                        ll ps[2] = {p1, p2}, us[2] = {u1, u2}, Ls[2] = {L1, L2};
                        ok = 1;
                        for (int q = 0; q < 2; q++) {
                            __int128 diff = (__int128)s * (s * s - ps[q] * ps[q])
                                           - (__int128)us[q] * Ls[q] * Ls[q];
                            if (diff > 0) {
                                __int128 B = (__int128)2 * ps[q] * s;
                                if (diff * diff > B * B * D) ok = 0;
                            }
                        }
                    }
                    if (ok) add_triangle(L1, L2, aa, &total);
                }
            }
        }
        i = j;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "p998.c"
        exe = Path(tmp) / "p998"
        src.write_text(C_SOURCE)
        subprocess.run(["gcc", "-O2", str(src), "-o", str(exe), "-lm"],
                       check=True, capture_output=True, text=True)

        def T(n):
            out = subprocess.run([str(exe), str(n)], check=True,
                                 capture_output=True, text=True).stdout
            return int(out.strip())

        assert T(40) == 346
        assert T(400) == 76402
        assert T(2000) == 3237036
        return T(10 ** 6)


if __name__ == "__main__":
    print(solve())

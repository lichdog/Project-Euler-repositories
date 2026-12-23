"""Clock grid after many rectangular hour increments.

https://projecteuler.net/problem=790

Approach: sweep a vertical line over the rectangle x-boundaries.  A
segment tree over compressed y-coordinates maintains, for the current
x-slab, the total y-width of cells whose covering count is r (mod 12)
for each r, with lazy rotation of the histogram on interval add/remove.
Each slab contributes width * sum_r hist[r] * (hour(r) - 12) on top of
the initial total 12 * M^2.  An embedded C helper does the sweep.

Answer: 16585056588495119
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const long long MODM = 50515093LL;
typedef struct { long long x; int y1, y2, delta; } Event;
static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long*)a, y = *(const long long*)b;
    return (x > y) - (x < y);
}
static int cmp_event(const void *a, const void *b) {
    long long x = ((const Event*)a)->x, y = ((const Event*)b)->x;
    return (x > y) - (x < y);
}
static long long *ys;
static long long (*hist)[12];
static int *lazy;
static void apply(int node, int delta) {
    delta = ((delta % 12) + 12) % 12;
    if (!delta) return;
    long long tmp[12];
    for (int i = 0; i < 12; i++) tmp[(i + delta) % 12] = hist[node][i];
    memcpy(hist[node], tmp, sizeof(tmp));
    lazy[node] = (lazy[node] + delta) % 12;
}
static void push(int node) {
    if (lazy[node]) {
        apply(node * 2, lazy[node]);
        apply(node * 2 + 1, lazy[node]);
        lazy[node] = 0;
    }
}
static void build(int node, int l, int r) {
    if (r - l == 1) { hist[node][0] = ys[l + 1] - ys[l]; return; }
    int mid = (l + r) / 2;
    build(node * 2, l, mid);
    build(node * 2 + 1, mid, r);
    hist[node][0] = hist[node * 2][0] + hist[node * 2 + 1][0];
}
static void update(int node, int l, int r, int ql, int qr, int delta) {
    if (qr <= l || r <= ql) return;
    if (ql <= l && r <= qr) { apply(node, delta); return; }
    push(node);
    int mid = (l + r) / 2;
    update(node * 2, l, mid, ql, qr, delta);
    update(node * 2 + 1, mid, r, ql, qr, delta);
    for (int i = 0; i < 12; i++)
        hist[node][i] = hist[node * 2][i] + hist[node * 2 + 1][i];
}
static int lower_idx(long long *arr, int n, long long v) {
    int lo = 0, hi = n;
    while (lo < hi) { int mid = (lo + hi) / 2; if (arr[mid] < v) lo = mid + 1; else hi = mid; }
    return lo;
}
int main(int argc, char **argv) {
    int T = atoi(argv[1]);
    long long *x1 = malloc((T + 1) * sizeof(long long));
    long long *x2 = malloc((T + 1) * sizeof(long long));
    long long *y1 = malloc((T + 1) * sizeof(long long));
    long long *y2 = malloc((T + 1) * sizeof(long long));
    ys = malloc((2 * T + 2) * sizeof(long long));
    long long S = 290797;
    // S_0 = 290797; step t uses S_{4t-4..4t-1}
    long long seq[4];
    for (int t = 1; t <= T; t++) {
        for (int i = 0; i < 4; i++) {
            seq[i] = S;
            S = S * S % MODM;
        }
        x1[t] = seq[0] < seq[1] ? seq[0] : seq[1];
        x2[t] = seq[0] < seq[1] ? seq[1] : seq[0];
        y1[t] = seq[2] < seq[3] ? seq[2] : seq[3];
        y2[t] = seq[2] < seq[3] ? seq[3] : seq[2];
        ys[2 * t - 2] = y1[t];
        ys[2 * t - 1] = y2[t] + 1;
    }
    if (T == 0) { printf("%lld\n", 12LL * MODM * MODM); return 0; }
    qsort(ys, 2 * T, sizeof(long long), cmp_ll);
    int ny = 0;
    for (int i = 0; i < 2 * T; i++)
        if (i == 0 || ys[i] != ys[i - 1]) ys[ny++] = ys[i];
    int leaves = ny - 1;
    hist = calloc(4 * leaves + 4, sizeof(*hist));
    lazy = calloc(4 * leaves + 4, sizeof(int));
    build(1, 0, leaves);
    Event *ev = malloc(2 * T * sizeof(Event));
    for (int t = 1; t <= T; t++) {
        int a = lower_idx(ys, ny, y1[t]);
        int b = lower_idx(ys, ny, y2[t] + 1);
        ev[2 * t - 2] = (Event){x1[t], a, b, 1};
        ev[2 * t - 1] = (Event){x2[t] + 1, a, b, -1};
    }
    qsort(ev, 2 * T, sizeof(Event), cmp_event);
    __int128 total = (__int128)12 * MODM * MODM;
    int i = 0;
    while (i < 2 * T) {
        long long x = ev[i].x;
        while (i < 2 * T && ev[i].x == x) {
            update(1, 0, leaves, ev[i].y1, ev[i].y2, ev[i].delta);
            i++;
        }
        if (i < 2 * T) {
            long long dx = ev[i].x - x;
            __int128 adj = 0;
            for (int r = 1; r < 12; r++) adj += (__int128)hist[1][r] * (r - 12);
            total += (__int128)dx * adj;
        }
    }
    long long hi = (long long)(total / 1000000000);
    long long lo = (long long)(total % 1000000000);
    if (hi) printf("%lld%09lld\n", hi, lo);
    else printf("%lld\n", lo);
    return 0;
}
"""


def C(t: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "clock.c")
        exe = os.path.join(td, "clock")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(t)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = C(100000)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

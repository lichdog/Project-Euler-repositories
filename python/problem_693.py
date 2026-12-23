"""Problem 693: Maximum length of the squaring-mod-increasing-modulus sequence over starting moduli up to 3,000,000.
https://projecteuler.net/problem=693
Approach: For a starting modulus x let H(x) be the latest index at which any sequence starting at x can terminate, so g(x) = H(x) - x + 1. H(x) is evaluated by simulating the set of values still alive at each index (starting from all values below x; the set coalesces rapidly). H is non-decreasing -- a longest sequence from x, viewed from index x+1, is a candidate sequence starting there -- so g is maximised at the left end of each plateau of H, and successive plateaus are located by binary search. The simulation runs in an embedded C helper.
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int *cur, *next, *stamp, *pair_stamp, *cache;
static int stamp_cap, cur_mark = 1;

/* Latest termination index over all starting values y < x. */
static long long H_of_x(int x) {
    if (cache[x] >= 0) return cache[x];
    if (x <= 2) { cache[x] = x; return x; }
    /* Frontier at index x+1: squares y^2 mod x for 2 <= y < x.
       y and x-y give the same square, and consecutive squares are
       updated incrementally. */
    int cur_n = 0;
    cur_mark++;
    int sq = 4 % x;
    for (int v = 2; v <= x / 2; v++) {
        if (sq > 1 && stamp[sq] != cur_mark) {
            stamp[sq] = cur_mark;
            cur[cur_n++] = sq;
        }
        sq += 2 * v + 1;
        if (sq >= x) sq -= x;
        if (sq >= x) sq -= x;
    }
    int z = x + 1;
    if (cur_n == 0) { cache[x] = z; return z; }
    while (1) {
        int next_n = 0;
        cur_mark++;
        if (cur_mark > 2000000000) {
            memset(stamp, 0, stamp_cap * sizeof(int));
            memset(pair_stamp, 0, stamp_cap * sizeof(int));
            cur_mark = 1;
        }
        double inv = 1.0 / z;
        for (int i = 0; i < cur_n; i++) {
            int v = cur[i];
            int r = v <= z / 2 ? v : z - v;  /* r^2 = v^2 (mod z) */
            if (pair_stamp[r] == cur_mark) continue;
            pair_stamp[r] = cur_mark;
            uint64_t a = (uint64_t)r * r;
            uint64_t q = (uint64_t)(a * inv);
            if (q * (uint64_t)z > a) q--;
            uint64_t w = a - q * (uint64_t)z;
            while (w >= (uint64_t)z) w -= z;
            if (w > 1 && stamp[w] != cur_mark) {
                stamp[w] = cur_mark;
                next[next_n++] = (int)w;
            }
        }
        z++;
        if (next_n == 0) break;
        int *tmp = cur; cur = next; next = tmp;
        cur_n = next_n;
    }
    cache[x] = z;
    return z;
}

int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    cache = malloc((N + 1) * sizeof(int));
    for (int i = 0; i <= N; i++) cache[i] = -1;
    stamp_cap = N + 2000000;
    cur = malloc(stamp_cap * sizeof(int));
    next = malloc(stamp_cap * sizeof(int));
    stamp = calloc(stamp_cap, sizeof(int));
    pair_stamp = calloc(stamp_cap, sizeof(int));

    long long Tmax = H_of_x(N);
    long long best = Tmax - N + 1;
    int x = 2;
    /* A plateau starting beyond Tmax - best cannot beat the record,
       since g at its start is at most Tmax - x + 1. */
    while (x <= N && x <= Tmax - best) {
        long long T = H_of_x(x);
        long long g = T - x + 1;
        if (g > best) best = g;
        if (x == N) break;
        long long hi = T + 1;          /* H(T+1) > T, so plateau ends by then */
        if (hi > N) hi = N;
        long long cap = Tmax - best + 1;
        if (hi > cap) hi = cap;
        int lo = x + 1, hi_i = (int)hi, ans = N + 1;
        while (lo <= hi_i) {
            int mid = lo + (hi_i - lo) / 2;
            if (H_of_x(mid) > T) { ans = mid; hi_i = mid - 1; }
            else lo = mid + 1;
        }
        if (ans > N) break;
        x = ans;
    }
    printf("%lld\n", best);
    return 0;
}
"""


def solve(n=3_000_000):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as fh:
            fh.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

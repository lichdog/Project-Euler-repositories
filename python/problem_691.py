"""Problem 691: Sum over k of the longest substring occurring at least k times in a 5,000,000-character binary string.
https://projecteuler.net/problem=691
Approach: The string is c_i = a_i XOR b_i with a_i the Thue-Morse bit (parity of popcount(i)) and b_i = floor((i+1)/phi) - floor(i/phi), the latter computed exactly with an integer square root. A suffix automaton built in an embedded C helper gives, for every state, the longest substring length and its occurrence count; taking maxima by occurrence count and then a suffix maximum yields L(k) for all k.
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

typedef struct {
    int next[2];
    int link;
    int len;
    int occ;
} State;

static uint64_t isqrt_u64(uint64_t x) {
    uint64_t r = (uint64_t)sqrtl((long double)x);
    while ((unsigned __int128)(r + 1) * (r + 1) <= x) r++;
    while ((unsigned __int128)r * r > x) r--;
    return r;
}
/* floor(i / phi) = floor(i*(sqrt(5)-1)/2) */
static long long floor_div_phi(long long i) {
    uint64_t m = isqrt_u64(5ULL * (uint64_t)i * (uint64_t)i);
    return (long long)((m - (uint64_t)i) / 2);
}

int main(int argc, char **argv) {
    int n = atoi(argv[1]);
    State *st = malloc((2LL * n + 5) * sizeof(State));
    int sz = 1, last = 0;
    st[0].next[0] = st[0].next[1] = -1;
    st[0].link = -1;
    st[0].len = 0;
    st[0].occ = 0;

    long long prev_floor = 0;  /* floor(0/phi) */
    for (int i = 0; i < n; i++) {
        long long next_floor = floor_div_phi(i + 1);
        int b = (int)(next_floor - prev_floor);
        prev_floor = next_floor;
        int a = __builtin_parity((unsigned)i);
        int c = a ^ b;

        int cur = sz++;
        st[cur].len = st[last].len + 1;
        st[cur].occ = 1;
        st[cur].next[0] = st[cur].next[1] = -1;
        int p = last;
        while (p != -1 && st[p].next[c] == -1) {
            st[p].next[c] = cur;
            p = st[p].link;
        }
        if (p == -1) {
            st[cur].link = 0;
        } else {
            int q = st[p].next[c];
            if (st[p].len + 1 == st[q].len) {
                st[cur].link = q;
            } else {
                int clone = sz++;
                st[clone] = st[q];
                st[clone].len = st[p].len + 1;
                st[clone].occ = 0;
                while (p != -1 && st[p].next[c] == q) {
                    st[p].next[c] = clone;
                    p = st[p].link;
                }
                st[q].link = st[cur].link = clone;
            }
        }
        last = cur;
    }

    /* counting sort states by length, propagate occurrence counts */
    int *cnt_len = calloc(n + 1, sizeof(int));
    for (int i = 0; i < sz; i++) cnt_len[st[i].len]++;
    for (int i = 1; i <= n; i++) cnt_len[i] += cnt_len[i - 1];
    int *order = malloc(sz * sizeof(int));
    for (int i = sz - 1; i >= 0; i--) order[--cnt_len[st[i].len]] = i;
    for (int i = sz - 1; i > 0; i--) {
        int v = order[i];
        if (st[v].link >= 0) st[st[v].link].occ += st[v].occ;
    }

    int *best = calloc(n + 1, sizeof(int));
    for (int i = 1; i < sz; i++) {
        int occ = st[i].occ;
        if (occ > 0 && st[i].len > best[occ]) best[occ] = st[i].len;
    }
    long long total = 0;
    int suffix_max = 0;
    for (int k = n; k >= 1; k--) {
        if (best[k] > suffix_max) suffix_max = best[k];
        total += suffix_max;
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve(n=5_000_000):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as fh:
            fh.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

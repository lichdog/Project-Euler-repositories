"""Problem 963: Fair settings in the ternary digit-removal game, N=10^5.
Approach: A number on the first player's paper is a partizan game component;
the second player's numbers are its mirror images, so a setting is fair iff
v(a)+v(b)=v(c)+v(d).  Scanning the ternary expansion gives
v = -f + sum of infinitesimal tokens h_z, where f starts at 0, increases by 1
on digit 1, and on digit 0 is halved if f<=2 and decreased by 1 otherwise;
digit 2 creates a token h_0, and a 0 read before any 1 upgrades every token
h_z to h_{z+1} (h_0=*, h_{z+1}={h_z,0|0}, the up-star hierarchy, whose token
counts are unique apart from h_0 parity).  Hence each number has a type
(f, token counts, parity); counting unordered pairs by summed type in C and
summing squared pair counts gives the number of fair settings.
Answer: 55129975871328418
Link: https://projecteuler.net/problem=963
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct { uint64_t low; uint32_t f; } Type;
typedef struct { uint64_t low; uint32_t f; long long cnt; } Pair;
static int cmp_type(const void *a, const void *b) {
    const Type *x = a, *y = b;
    if (x->low != y->low) return x->low < y->low ? -1 : 1;
    return (x->f > y->f) - (x->f < y->f);
}
static int cmp_pair(const void *a, const void *b) {
    const Pair *x = a, *y = b;
    if (x->low != y->low) return x->low < y->low ? -1 : 1;
    return (x->f > y->f) - (x->f < y->f);
}
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    Type *arr = malloc(sizeof(Type) * N);
    for (int x = 1; x <= N; x++) {
        int dig[16], nd = 0, tmp = x;
        while (tmp) { dig[nd++] = tmp % 3; tmp /= 3; }
        long long fnum = 0, fden = 1;
        int toks[16], nt = 0;
        for (int i = nd - 1; i >= 0; i--) {
            int ch = dig[i];
            if (ch == 1) fnum += fden;
            else if (ch == 2) toks[nt++] = 0;
            else {
                if (fnum == 0) for (int j = 0; j < nt; j++) toks[j]++;
                if (fnum <= 2 * fden) fden *= 2; else fnum -= fden;
            }
        }
        uint64_t low = 0;
        for (int j = 0; j < nt; j++) {
            int z = toks[j];
            if (z == 0) low ^= (1ULL << 50);
            else low += (1ULL << (5 * (z - 1)));
        }
        arr[x - 1].low = low;
        arr[x - 1].f = (uint32_t)(fnum * 2048 / fden);
    }
    qsort(arr, N, sizeof(Type), cmp_type);
    Pair *u = malloc(sizeof(Pair) * N);
    int D = 0;
    for (int i = 0; i < N; i++) {
        if (i && arr[i].low == arr[i-1].low && arr[i].f == arr[i-1].f) u[D-1].cnt++;
        else { u[D].low = arr[i].low; u[D].f = arr[i].f; u[D].cnt = 1; D++; }
    }
    Pair *pairs = malloc(sizeof(Pair) * (size_t)D * (D + 1) / 2);
    size_t np = 0;
    for (int i = 0; i < D; i++) for (int j = i; j < D; j++) {
        uint64_t low = u[i].low + u[j].low;
        if ((u[i].low >> 50 & 1) && (u[j].low >> 50 & 1)) low -= (1ULL << 51);
        pairs[np].low = low;
        pairs[np].f = u[i].f + u[j].f;
        pairs[np].cnt = (i == j) ? u[i].cnt * (u[i].cnt + 1) / 2
                                  : u[i].cnt * u[j].cnt;
        np++;
    }
    qsort(pairs, np, sizeof(Pair), cmp_pair);
    __int128 total = 0;
    for (size_t i = 0; i < np; ) {
        size_t j = i;
        __int128 c = 0;
        while (j < np && pairs[j].low == pairs[i].low && pairs[j].f == pairs[i].f)
            c += pairs[j++].cnt;
        total += c * c;
        i = j;
    }
    char buf[64];
    int pos = 63;
    buf[pos] = 0;
    if (!total) buf[--pos] = '0';
    while (total) { buf[--pos] = '0' + (int)(total % 10); total /= 10; }
    printf("%s\n", buf + pos);
    return 0;
}
"""


def _count(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


def solve():
    assert _count(5) == 21
    return _count(100000)


if __name__ == "__main__":
    print(solve())

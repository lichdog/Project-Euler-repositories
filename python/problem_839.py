"""Steps to sort beans into nondecreasing bowls by moving one bean right.

https://projecteuler.net/problem=839

Beans only move right, so the final row is the integer isotonic regression
of the initial row: pool-adjacent-violators blocks, each block levelled to
the floor/ceiling of its average with the larger values on the right, blocks
merged while ceil(average of left) > floor(average of right).  The number
of steps equals the sum over boundaries of the initial prefix sum minus the
final prefix sum.  A C helper generates the pseudorandom row, runs the
block stack, and accumulates the boundary differences for N = 10^7.

Answer: 150893234438294408
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    long long *counts = malloc(N * sizeof(long long));
    long long *sums = malloc(N * sizeof(long long));
    long long nb = 0;
    long long s = 290797;
    for (long long i = 0; i < N; i++) {
        counts[nb] = 1; sums[nb] = s; nb++;
        s = (s * s) % 50515093LL;
        while (nb >= 2) {
            long long cl = counts[nb - 2], sl = sums[nb - 2];
            long long cr = counts[nb - 1], sr = sums[nb - 1];
            long long ceil_l = (sl + cl - 1) / cl;
            long long floor_r = sr / cr;
            if (ceil_l <= floor_r) break;
            counts[nb - 2] = cl + cr; sums[nb - 2] = sl + sr; nb--;
        }
    }
    unsigned __int128 steps = 0;
    long long pref = 0;
    s = 290797;
    long long idx = 0;
    for (long long b = 0; b < nb; b++) {
        long long cnt = counts[b], sum = sums[b];
        long long q = sum / cnt, rem = sum % cnt;
        for (long long i = 0; i < cnt; i++) {
            long long cur = s;
            s = (s * s) % 50515093LL;
            long long final_v = q + (i >= cnt - rem ? 1 : 0);
            pref += cur - final_v;
            idx++;
            if (idx < N) steps += (unsigned long long)pref;
        }
    }
    char buf[64]; int pos = 63; buf[pos] = 0;
    if (steps == 0) buf[--pos] = '0';
    while (steps > 0) { buf[--pos] = '0' + (int)(steps % 10); steps /= 10; }
    printf("%s\n", buf + pos);
    return 0;
}
"""


def b_value(n, exe):
    out = subprocess.run([exe, str(n)], capture_output=True, text=True,
                         check=True)
    return int(out.stdout.strip())


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        assert b_value(5, exe) == 0
        assert b_value(6, exe) == 14263289
        assert b_value(100, exe) == 3284417556
        ans = b_value(10 ** 7, exe)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

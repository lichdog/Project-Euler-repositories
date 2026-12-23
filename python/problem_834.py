"""Divisibility indices in an add-and-divide sequence, summed over n.

https://projecteuler.net/problem=834

The m-th term starting from n is (m+1)(2n+m)/2.  With d = n+m, divisibility
of the term by d reduces to d | n(n-1) with the 2-adic valuation of d equal
to 0 or to s = v2(n(n-1)).  Writing o for the odd part of n(n-1), the valid
d > n are the odd divisors of o and s-shifted copies 2^s * d, contributing
d - n each.  A small C helper sieves smallest prime factors, enumerates the
divisors of o for every n up to 1234567, and accumulates the total.

Answer: 1254404167198752370
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    int *spf = malloc((N + 1) * sizeof(int));
    for (int i = 0; i <= N; i++) spf[i] = i;
    for (int i = 2; (long long)i * i <= N; i++)
        if (spf[i] == i)
            for (int j = i * i; j <= N; j += i)
                if (spf[j] == j) spf[j] = i;
    unsigned __int128 total = 0;
    long long divs[8192];
    for (int n = 3; n <= N; n++) {
        int primes[16], exps[16], nf = 0, s = 0;
        for (int t = 0; t < 2; t++) {
            int x = t == 0 ? n : n - 1;
            while (x % 2 == 0) { x /= 2; s++; }
            while (x > 1) {
                int p = spf[x], e = 0;
                while (x % p == 0) { x /= p; e++; }
                primes[nf] = p; exps[nf] = e; nf++;
            }
        }
        int nd = 1; divs[0] = 1;
        for (int i = 0; i < nf; i++) {
            int cur = nd; long long mult = 1;
            for (int e = 1; e <= exps[i]; e++) {
                mult *= primes[i];
                for (int j = 0; j < cur; j++) divs[nd++] = divs[j] * mult;
            }
        }
        long long shift = 1LL << s;
        for (int i = 0; i < nd; i++) {
            long long d = divs[i];
            if (d > n) total += (unsigned long long)(d - n);
            long long d2 = d * shift;
            if (d2 > n) total += (unsigned long long)(d2 - n);
        }
    }
    char buf[64]; int pos = 63; buf[pos] = 0;
    if (total == 0) buf[--pos] = '0';
    while (total > 0) { buf[--pos] = '0' + (int)(total % 10); total /= 10; }
    printf("%s\n", buf + pos);
    return 0;
}
"""


def u_value(n, exe):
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
        assert u_value(100, exe) == 612572
        ans = u_value(1234567, exe)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

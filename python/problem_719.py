"""Sum of S-numbers up to 10^12.

https://projecteuler.net/problem=719

An S-number is a square m^2 whose decimal digits can be split into at
least two parts summing to m.  For each m up to 10^6 a depth-first
search over split positions, pruning parts that already exceed the
remaining sum, decides the property; a C helper runs the search for
all m and accumulates the sum of squares.

Answer: 128088830547982
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int digits[12];
static int length;

static int can_split(int pos, long long remaining, int parts) {
    if (pos == length) return remaining == 0 && parts >= 2;
    if (remaining == 0) {
        /* Remaining suffix must split into zero parts. */
        for (int i = pos; i < length; i++)
            if (digits[i] != 0) return 0;
        return parts >= 1;
    }
    long long part = 0;
    for (int end = pos; end < length; end++) {
        part = part * 10 + digits[end];
        if (part > remaining) break;
        if (end == length - 1) {
            if (part == remaining && parts >= 1) return 1;
        } else if (can_split(end + 1, remaining - part, parts + 1)) {
            return 1;
        }
    }
    return 0;
}

static void print_u128(unsigned __int128 x) {
    char buf[64];
    int i = 0;
    if (x == 0) { printf("0\n"); return; }
    while (x > 0) {
        buf[i++] = '0' + (int)(x % 10);
        x /= 10;
    }
    while (i > 0) putchar(buf[--i]);
    putchar('\n');
}

int main(void) {
    unsigned __int128 sum = 0;
    for (long long m = 1; m <= 1000000; m++) {
        long long n = m * m;
        int rev[12], len = 0;
        long long tmp = n;
        if (tmp == 0) rev[len++] = 0;
        while (tmp > 0) { rev[len++] = (int)(tmp % 10); tmp /= 10; }
        length = len;
        for (int i = 0; i < len; i++) digits[i] = rev[len - 1 - i];
        if (can_split(0, m, 0)) sum += (unsigned __int128)n;
        if (m == 100) print_u128(sum);  /* T(10^4) */
    }
    print_u128(sum);  /* T(10^12) */
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], capture_output=True, text=True, check=True)
    values = [int(x) for x in out.stdout.split()]
    assert values[0] == 41333
    return values[1]


if __name__ == "__main__":
    print(solve())

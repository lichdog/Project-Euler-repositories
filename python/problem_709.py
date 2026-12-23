"""Number of even-bag packings, via Entringer numbers.

https://projecteuler.net/problem=709

Packings are increasing forests in which every bag contains an even
number of child bags.  If F is the exponential generating function for
such forests and T that for one tree, removing the oldest bag gives
T' = cosh(T) and F = exp(T), so F' = (F^2 + 1)/2 with F(0) = 1, i.e.
F = sec(x) + tan(x): the counts are the Euler zigzag numbers.  These
are refined by the Entringer numbers E(r, k) with E(0, 0) = 1,
E(r, 0) = 0 for r >= 1 and E(r, k) = E(r, k-1) + E(r-1, r-k); the
answer f(n) is E(n, n).  The triangle has O(n^2/2) entries, computed
modulo 1,020,202,009 in a small C helper.

Answer: 773479144
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static const uint32_t MOD = 1020202009u;
int main(int argc, char **argv) {
    int max_n = 0;
    for (int i = 1; i < argc; i++) {
        int n = atoi(argv[i]);
        if (n > max_n) max_n = n;
    }
    uint32_t *prev = calloc(max_n + 1, sizeof(uint32_t));
    uint32_t *cur = calloc(max_n + 1, sizeof(uint32_t));
    prev[0] = 1;  /* row 0 */
    for (int r = 1; r <= max_n; r++) {
        cur[0] = 0;
        for (int k = 1; k <= r; k++) {
            uint32_t v = cur[k - 1] + prev[r - k];
            if (v >= MOD) v -= MOD;
            cur[k] = v;
        }
        for (int i = 1; i < argc; i++)
            if (atoi(argv[i]) == r) printf("%u\n", cur[r]);
        uint32_t *tmp = prev; prev = cur; cur = tmp;
    }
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
        out = subprocess.run([exe, "4", "8", "24680"],
                             capture_output=True, text=True, check=True)
    values = [int(x) for x in out.stdout.split()]
    assert values[0] == 5
    assert values[1] == 1385
    return values[2]


if __name__ == "__main__":
    print(solve())

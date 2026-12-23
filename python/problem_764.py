"""
Project Euler 764: Asymmetric Diophantine Equation
https://projecteuler.net/problem=764

Sum of x + y + z over primitive positive solutions of
16x^2 + y^4 = z^2 with x, y, z <= 10^16, modulo 10^9.

Approach: writing the equation as (z - 4x)(z + 4x) = y^4 and using
coprimality gives three parametrisations.  For odd y, with odd
coprime 1 <= r < s:
    x = (s^4 - r^4)/8, y = rs, z = (s^4 + r^4)/2.
For y divisible by 4 there are two families, with coprime r, s:
    x = 4r^4 - s^4, y = 4rs, z = 16r^4 + 4s^4  (s odd, 2r^2 > s^2),
    x = r^4 - 4s^4, y = 4rs, z = 4r^4 + 16s^4  (r odd, r^2 > 2s^2).
Only z <= N needs to be imposed, since x < z/4 and y^2 < z.  The
parameter pairs are enumerated in an embedded C helper, using a
smallest-prime-factor sieve for the coprimality tests.  This gives
S(100) = 81, S(10^4) = 112851 and S(10^7) mod 10^9 = 248876211,
as in the statement.

Answer: 255228881
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef unsigned __int128 u128;
static int spf[200001];

static int coprime(int a, int b) {
    while (b) { int t = a % b; a = b; b = t; }
    return a == 1;
}

int main(int argc, char **argv) {
    uint64_t N = argc > 1 ? strtoull(argv[1], NULL, 10)
                          : 10000000000000000ULL;
    const uint64_t MOD = 1000000000ULL;
    uint64_t total = 0;

    /* Type I: odd coprime r < s, z = (s^4 + r^4)/2 <= N */
    for (uint64_t s = 3;; s += 2) {
        u128 s4 = (u128)s * s * s * s;
        if (s4 > 2 * (u128)N) break;
        for (uint64_t r = 1; r < s; r += 2) {
            u128 r4 = (u128)r * r * r * r;
            if (s4 + r4 > 2 * (u128)N) continue;
            if (!coprime((int)r, (int)s)) continue;
            uint64_t x = (uint64_t)((s4 - r4) / 8);
            uint64_t y = r * s;
            uint64_t z = (uint64_t)((s4 + r4) / 2);
            total = (total + x % MOD + y % MOD + z % MOD) % MOD;
        }
    }
    /* Type IIa: s odd, 2r^2 > s^2, z = 16r^4 + 4s^4 <= N */
    for (uint64_t r = 1;; r++) {
        u128 r4 = (u128)r * r * r * r;
        if (16 * r4 > (u128)N) break;
        for (uint64_t s = 1;; s += 2) {
            if (2 * r * r <= s * s) break;
            u128 s4 = (u128)s * s * s * s;
            if (16 * r4 + 4 * s4 > (u128)N) break;
            if (!coprime((int)r, (int)s)) continue;
            uint64_t x = (uint64_t)(4 * r4 - s4);
            uint64_t y = 4 * r * s;
            uint64_t z = (uint64_t)(16 * r4 + 4 * s4);
            total = (total + x % MOD + y % MOD + z % MOD) % MOD;
        }
    }
    /* Type IIb: r odd, r^2 > 2s^2, z = 4r^4 + 16s^4 <= N */
    for (uint64_t r = 1;; r += 2) {
        u128 r4 = (u128)r * r * r * r;
        if (4 * r4 > (u128)N) break;
        for (uint64_t s = 1;; s++) {
            if (r * r <= 2 * s * s) break;
            u128 s4 = (u128)s * s * s * s;
            if (4 * r4 + 16 * s4 > (u128)N) break;
            if (!coprime((int)r, (int)s)) continue;
            uint64_t x = (uint64_t)(r4 - 4 * s4);
            uint64_t y = 4 * r * s;
            uint64_t z = (uint64_t)(4 * r4 + 16 * s4);
            total = (total + x % MOD + y % MOD + z % MOD) % MOD;
        }
    }
    printf("%llu\n", (unsigned long long)total);
    return 0;
}
"""


def compute(limit: int) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(
            ["cc", "-O2", "-o", str(binary), str(source), "-lm"], check=True
        )
        output = subprocess.run(
            [str(binary), str(limit)], check=True, capture_output=True, text=True
        ).stdout.strip()
    return int(output)


def solve() -> int:
    answer = compute(10**16)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

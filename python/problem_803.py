"""Project Euler 803: first occurrence of a word in a Rand48 letter stream.
https://projecteuler.net/problem=803

Approach: recover the unique 48-bit state producing each nine-letter word.
Splitting the state as x + 2^24*y, the output letters modulo 4 depend only
on x, so an embedded C search filters the 2^24 values of x (64 survive)
and then scans y for each survivor.  The distance between the two states
in the full-period LCG is found by 2-adic lifting: applying the jump
F^(2^k) exactly when bit k of the current state differs from the target
reaches the target, because F^(2^k)(a) - a has 2-adic valuation k.

Answer: 9300900470636
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdint.h>
typedef uint64_t u64;
static const u64 A = 25214903917ULL, C = 11, MASK = (1ULL << 48) - 1;
static int code(char ch) { return (ch >= 'a' && ch <= 'z') ? ch - 'a' : 26 + ch - 'A'; }
static int check(u64 a, const char *s) {
    for (int i = 0; i < 9; i++) {
        if ((int)((a >> 16) % 52) != code(s[i])) return 0;
        a = (A * a + C) & MASK;
    }
    return 1;
}
static u64 recover(const char *s) {
    int target[9];
    for (int i = 0; i < 9; i++) target[i] = code(s[i]);
    u64 found = 0;
    for (u64 x = 0; x < (1ULL << 24); x++) {
        u64 a = x; int ok = 1;
        for (int i = 0; i < 9; i++) {
            if ((int)((a >> 16) % 4) != target[i] % 4) { ok = 0; break; }
            a = (A * a + C) & MASK;
        }
        if (!ok) continue;
        for (u64 y = 0; y < (1ULL << 24); y++) {
            u64 a0 = x + (y << 24);
            if ((int)((a0 >> 16) % 52) != target[0]) continue;
            if (check(a0, s)) found = a0;
        }
    }
    return found;
}
int main(void) {
    u64 start = recover("PuzzleOne");
    u64 target = recover("LuckyText");
    u64 Ak[48], Ck[48];
    Ak[0] = A; Ck[0] = C;
    for (int k = 1; k < 48; k++) {
        Ck[k] = (Ak[k-1] * Ck[k-1] + Ck[k-1]) & MASK;
        Ak[k] = (Ak[k-1] * Ak[k-1]) & MASK;
    }
    u64 cur = start, t = 0;
    for (int k = 0; k < 48; k++) {
        if (((cur >> k) & 1) != ((target >> k) & 1)) {
            cur = (Ak[k] * cur + Ck[k]) & MASK;
            t += 1ULL << k;
        }
    }
    if (cur != target) return 1;
    printf("%llu\n", (unsigned long long)t);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout.strip()
    ans = int(out)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

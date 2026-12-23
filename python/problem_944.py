"""Problem 944: Sum, over all subsets of [10^14], of the sum of element divisors, modulo 1234567891.
Approach: x contributes to exactly those subsets containing x and another multiple of x, giving
2^(n-1)-2^(n-floor(n/x)) subsets.  Grouping x by floor(n/x) leaves about 2*sqrt(n) groups;
powers of two for the group exponents are supplied by a baby-step/giant-step table in C.
Answer: 1228599511
Link: https://projecteuler.net/problem=944
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static const long long MOD = 1234567891LL;
static long long modpow_ll(long long a, long long e) {
    long long r = 1;
    while (e) {
        if (e & 1) r = (long long)((__int128)r * a % MOD);
        a = (long long)((__int128)a * a % MOD);
        e >>= 1;
    }
    return r;
}
int main(int argc, char **argv) {
    long long n = atoll(argv[1]);
    const long long B = 10000000LL;
    uint32_t *baby = malloc(B * sizeof(uint32_t));
    long long giant_count = n / B + 2;
    uint32_t *giant = malloc(giant_count * sizeof(uint32_t));
    baby[0] = 1;
    for (long long i = 1; i < B; i++) baby[i] = (uint32_t)((baby[i-1] * 2LL) % MOD);
    long long step = modpow_ll(2, B);
    giant[0] = 1;
    for (long long i = 1; i < giant_count; i++)
        giant[i] = (uint32_t)((__int128)giant[i-1] * step % MOD);
    /* sum_x x * 2^(n-floor(n/x)) */
    long long sub = 0;
    long long l = 1;
    while (l <= n) {
        long long q = n / l;
        long long r = n / q;
        __int128 cnt = r - l + 1;
        __int128 sumx = (__int128)(l + r) * cnt / 2;
        long long e = n - q;
        long long pw = (long long)((__int128)giant[e / B] * baby[e % B] % MOD);
        sub = (sub + (long long)(sumx % MOD) * pw) % MOD;
        l = r + 1;
    }
    long long total = modpow_ll(2, n - 1);
    __int128 tri = (__int128)n * (n + 1) / 2;
    total = (long long)((__int128)total * (long long)(tri % MOD) % MOD);
    long long ans = (total - sub) % MOD;
    if (ans < 0) ans += MOD;
    printf("%lld\n", ans);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, "100000000000000"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())

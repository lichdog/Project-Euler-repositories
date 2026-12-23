"""Amidakuji arrangements returning three objects to their start.

https://projecteuler.net/problem=837

Rungs are the transpositions A = (12) and B = (23) in S3; count words with
m A's and n B's whose product is the identity.  Grouping the word into
consecutive pairs (m, n odd), a pair is AA, BB, AB or BA.  If k pairs are
mixed, the pair types can be arranged in
    T_k = t! / (((m-k)/2)! ((n-k)/2)! k!),   t = (m+n)/2,
ways, and the orientations of the mixed pairs give the identity in
R_k = (2^k - 2)/3 ways (k odd).  A C helper evaluates the initial T_1 as a
ratio of two long products and steps k by 2 with the recurrence
T_{k+2}/T_k = (m-k)(n-k) / (4(k+1)(k+2)), inverting denominators in
batches, all modulo 1234567891.

Answer: 428074856
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static const uint64_t MOD = 1234567891ULL;
static uint64_t MU;
static inline uint64_t mulmod(uint64_t a, uint64_t b) {
    unsigned __int128 x = (unsigned __int128)a * b;
    uint64_t q = (uint64_t)((x * MU) >> 64);
    uint64_t r = (uint64_t)x - q * MOD;
    while (r >= MOD) r -= MOD;
    return r;
}
static uint64_t powmod(uint64_t a, uint64_t e) {
    uint64_t r = 1;
    while (e) { if (e & 1) r = mulmod(r, a); a = mulmod(a, a); e >>= 1; }
    return r;
}
int main(int argc, char **argv) {
    MU = (uint64_t)(((unsigned __int128)1 << 64) / MOD);
    long long m = atoll(argv[1]), n = atoll(argv[2]);
    long long t = (m + n) / 2;
    long long a = (m - 1) / 2, b = (n - 1) / 2;
    /* T_1 = t! / (a! b!) */
    uint64_t num = 1, den = 1;
    for (long long i = b + 1; i <= t; i++) num = mulmod(num, i % MOD);
    for (long long i = 2; i <= a; i++) den = mulmod(den, i % MOD);
    uint64_t tk = mulmod(num, powmod(den, MOD - 2));
    uint64_t pow2k = 2;                 /* 2^k for k = 1 */
    uint64_t inv3 = powmod(3, MOD - 2);
    uint64_t total = 0;
    const int BLOCK = 1 << 16;
    uint64_t *denoms = malloc(BLOCK * sizeof(uint64_t));
    uint64_t *prefix = malloc(BLOCK * sizeof(uint64_t));
    long long k = 1;
    while (k <= m) {
        long long block_end = k + 2LL * BLOCK;
        if (block_end > m + 2) block_end = m + 2;
        int cnt = (int)((block_end - k) / 2);
        for (int i = 0; i < cnt; i++) {
            long long kk = k + 2LL * i;
            denoms[i] = mulmod(4 * (kk + 1) % MOD, (kk + 2) % MOD);
            prefix[i] = denoms[i];
            if (i) prefix[i] = mulmod(prefix[i], prefix[i - 1]);
        }
        uint64_t suffix_inv = powmod(prefix[cnt - 1], MOD - 2);
        for (int i = cnt - 1; i >= 0; i--) {
            /* process term for kk = k + 2i in reverse would need tk values;
               instead store inverses in denoms via a second pass below */
            uint64_t inv = suffix_inv;
            if (i) inv = mulmod(inv, prefix[i - 1]);
            suffix_inv = mulmod(suffix_inv, denoms[i]);
            denoms[i] = inv;
        }
        for (int i = 0; i < cnt; i++) {
            long long kk = k + 2LL * i;
            uint64_t rk = mulmod((pow2k + MOD - 2) % MOD, inv3);
            total += mulmod(tk, rk);
            if (total >= (1ULL << 62)) total %= MOD;
            if (kk + 2 <= m) {
                uint64_t numr = mulmod((m - kk) % MOD, (n - kk) % MOD);
                tk = mulmod(mulmod(tk, numr), denoms[i]);
                pow2k = mulmod(pow2k, 4);
            }
        }
        k = block_end;
    }
    printf("%llu\n", (unsigned long long)(total % MOD));
    return 0;
}
"""


def a_value(m, n, exe):
    out = subprocess.run([exe, str(m), str(n)], capture_output=True,
                         text=True, check=True)
    return int(out.stdout.strip())


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        assert a_value(3, 3, exe) == 2
        assert a_value(123, 321, exe) == 172633303
        ans = a_value(123456789, 987654321, exe)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Project Euler 801: sum over a prime interval of counts of x^y = y^x (mod p).
https://projecteuler.net/problem=801

Approach: pairs both divisible by p contribute (p-1)^2.  Otherwise, writing
x and y through a primitive root reduces the condition to ad = bc in
(Z/(p-1))^4, whose count is multiplicative and equals
prod_{q^k || p-1} q^(2k-1) (q^(k+1)+q^k-1).  A segmented sieve in an
embedded C helper finds the primes in [10^16, 10^16+10^6] and factors
each p-1 segmentally (the leftover cofactor is 1 or prime, since the
square of the first prime above 10^8 already exceeds the interval).

Answer: 638129754
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef uint64_t u64;
const u64 MOD = 993353399ULL;
static u64 mulmod(u64 a, u64 b) { return (u128)a * b % MOD; }
static u64 powmod(u64 a, int e) {
    u64 r = 1; a %= MOD;
    while (e) { if (e & 1) r = mulmod(r, a); a = mulmod(a, a); e >>= 1; }
    return r;
}
int main(void) {
    const u64 L = 10000000000000000ULL;
    const int W = 1000000;
    const int lim = 100000000;
    char *iscomp = calloc(W + 1, 1);
    char *sieve = malloc(lim + 1);
    memset(sieve, 1, lim + 1); sieve[0] = sieve[1] = 0;
    for (int i = 2; (long long)i * i <= lim; i++)
        if (sieve[i]) for (int j = i * i; j <= lim; j += i) sieve[j] = 0;
    u64 *rem = malloc((W + 1) * sizeof(u64));
    u64 *prod = malloc((W + 1) * sizeof(u64));
    for (int i = 0; i <= W; i++) { rem[i] = L + i - 1; prod[i] = 1; }
    for (int p = 2; p <= lim; p++) if (sieve[p]) {
        u64 start = (L + p - 1) / p * (u64)p;
        if (start == (u64)p) start += p;
        for (u64 x = start; x <= L + W; x += p) iscomp[x - L] = 1;
        u64 first = ((L - 1 + p - 1) / p) * (u64)p;
        for (u64 x = first; x <= L + W - 1; x += p) {
            int i = (int)(x - (L - 1));
            int k = 0;
            while (rem[i] % p == 0) { rem[i] /= p; k++; }
            if (k) {
                u64 term = mulmod(powmod(p, 2 * k - 1),
                                  (powmod(p, k + 1) + powmod(p, k) + MOD - 1) % MOD);
                prod[i] = mulmod(prod[i], term);
            }
        }
    }
    u64 ans = 0;
    for (int i = 0; i <= W; i++) if (!iscomp[i]) {
        u64 p = L + i;
        if (rem[i] > 1) {
            u64 q = rem[i] % MOD;
            prod[i] = mulmod(prod[i], mulmod(q, (mulmod(q, q) + q + MOD - 1) % MOD));
        }
        u64 pm1 = (p - 1) % MOD;
        ans = (ans + mulmod(pm1, pm1) + prod[i]) % MOD;
    }
    printf("%llu\n", (unsigned long long)ans);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout.strip()
    ans = int(out)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

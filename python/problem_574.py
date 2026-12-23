"""Problem 574: Sum of smallest verifying numbers for primes below 3800.
https://projecteuler.net/problem=574
Approach: For prime p the cheapest verification uses the smallest prime q with q^2 > p, so every prime below q must divide A or B; enumerating which side each such prime divides turns the search into linear congruences for A, evaluated in compiled code.
"""
import ctypes
import math
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;
typedef __int128 i128;

typedef struct {
    u128 a;
    u128 b;
    u128 inv_a;  /* inverse of a modulo b, when b > 1 */
} Partition;

static int compare_partitions(const void *x, const void *y) {
    u128 a = ((const Partition *)x)->a;
    u128 b = ((const Partition *)y)->a;
    return (a > b) - (a < b);
}

static u128 mod_inverse(u128 a, u128 mod) {
    i128 old_r = (i128)a, r = (i128)mod;
    i128 old_s = 1, s = 0;
    while (r) {
        i128 quotient = old_r / r;
        i128 tmp = old_r - quotient * r;
        old_r = r; r = tmp;
        tmp = old_s - quotient * s;
        old_s = s; s = tmp;
    }
    if (old_s < 0) old_s += (i128)mod;
    return (u128)old_s;
}

static int64_t gcd64(int64_t a, int64_t b) {
    while (b) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static char result_buffer[128];

/* Sum of V(p) over the given primes, all sharing the same required
   prime divisors rs[0..rcount).  Returned as a decimal string. */
const char *verifying_prime_sum(const int32_t *primes, int64_t count,
                                const int32_t *rs, int64_t rcount) {
    int64_t subsets = 1LL << rcount;
    Partition *parts = (Partition *)malloc((size_t)subsets * sizeof(Partition));
    u128 R = 1;
    for (int64_t i = 0; i < rcount; i++) R *= (u128)rs[i];
    parts[0].a = 1;
    for (int64_t mask = 1; mask < subsets; mask++) {
        int bit = __builtin_ctzll((unsigned long long)mask);
        int64_t prev = mask ^ (1LL << bit);
        parts[mask].a = parts[prev].a * (u128)rs[bit];
    }
    for (int64_t mask = 0; mask < subsets; mask++) {
        parts[mask].b = R / parts[mask].a;
        parts[mask].inv_a = parts[mask].b > 1
            ? mod_inverse(parts[mask].a % parts[mask].b, parts[mask].b)
            : 0;
    }
    qsort(parts, (size_t)subsets, sizeof(Partition), compare_partitions);
    u128 total = 0;
    for (int64_t pi = 0; pi < count; pi++) {
        int64_t p = primes[pi];
        u128 best = R > (u128)p ? R : R + (u128)p;
        for (int64_t i = 0; i < subsets; i++) {
            u128 a = parts[i].a;
            u128 b = parts[i].b;
            if (a >= best) break;
            if (a < (u128)p && b < (u128)p) {
                /* Sum case A + B = p with a | A and b | B. */
                int64_t ai = (int64_t)a;
                int64_t bi = (int64_t)b;
                int64_t x = bi == 1 ? 1 : (int64_t)((p * (int64_t)parts[i].inv_a) % bi);
                if (x == 0) x = bi;
                for (; ai * x < p; x += bi) {
                    int64_t A = ai * x;
                    int64_t B = p - A;
                    if (B > 0 && B % bi == 0 && A >= B && gcd64(A, B) == 1 &&
                        (u128)A < best) {
                        best = (u128)A;
                    }
                }
            }
            /* Difference case A - B = p with a | A and b | B. */
            u128 x0 = b == 1 ? 1 : ((u128)p * parts[i].inv_a) % b;
            if (x0 == 0) continue;
            u128 A = a * x0;
            while (A <= (u128)p || A % (u128)p == 0) A += R;
            if (A < best) best = A;
        }
        total += best;
    }
    free(parts);
    char digits[128];
    int pos = 0;
    if (total == 0) digits[pos++] = '0';
    while (total > 0) {
        digits[pos++] = (char)('0' + (int)(total % 10));
        total /= 10;
    }
    for (int i = 0; i < pos; i++) result_buffer[i] = digits[pos - 1 - i];
    result_buffer[pos] = '\0';
    return result_buffer;
}
"""


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, is_p in enumerate(sieve) if is_p]


def solve(limit=3800):
    small_primes = primes_upto(100)
    groups = {}
    for p in primes_upto(limit - 1):
        q0 = next(q for q in small_primes if q * q > p)
        groups.setdefault(q0, []).append(p)
    tmp = tempfile.mkdtemp(prefix="pe574_")
    source = Path(tmp) / "verifying_primes.c"
    library = Path(tmp) / "verifying_primes.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.verifying_prime_sum.argtypes = [
        ctypes.POINTER(ctypes.c_int32),
        ctypes.c_int64,
        ctypes.POINTER(ctypes.c_int32),
        ctypes.c_int64,
    ]
    lib.verifying_prime_sum.restype = ctypes.c_char_p
    total = 0
    for q0, primes in sorted(groups.items()):
        rs = [r for r in small_primes if r < q0]
        prime_array = (ctypes.c_int32 * len(primes))(*primes)
        rs_array = (ctypes.c_int32 * max(1, len(rs)))(*(rs or [0]))
        result = lib.verifying_prime_sum(
            prime_array, len(primes), rs_array, len(rs)
        )
        total += int(result.decode())
    return total


if __name__ == "__main__":
    print(solve())

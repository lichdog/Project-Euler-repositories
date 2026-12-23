"""Problem 565: Sum of integers up to 10^11 whose divisor sum is divisible by 2017.
https://projecteuler.net/problem=565
Approach: 2017 divides sigma(i) exactly when some prime-power component p^e of i has order of p modulo 2017 dividing e+1; those components are either a large prime congruent to -1 modulo 2017 or one of finitely many small prime powers, and multiples of both kinds are marked segment by segment in compiled code.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;

static int64_t modpow64(int64_t a, int64_t e, int64_t mod) {
    int64_t r = 1 % mod;
    a %= mod;
    while (e) {
        if (e & 1) r = (r * a) % mod;
        a = (a * a) % mod;
        e >>= 1;
    }
    return r;
}

static int order_mod_2017(int64_t p) {
    int ord = 2016;
    const int factors[3] = {2, 3, 7};
    for (int i = 0; i < 3; i++) {
        int q = factors[i];
        while (ord % q == 0 && modpow64(p, ord / q, 2017) == 1) ord /= q;
    }
    return ord;
}

static char result_buffer[128];

const char *sigma_divisibility_sum(int64_t N) {
    int64_t sqrt_n = 1;
    while ((sqrt_n + 1) * (sqrt_n + 1) <= N) sqrt_n++;
    /* Primes up to sqrt(N) by a simple sieve. */
    char *is_composite = (char *)calloc((size_t)sqrt_n + 1, 1);
    int32_t *small_primes = (int32_t *)malloc((size_t)(sqrt_n + 1) * sizeof(int32_t));
    int64_t small_count = 0;
    for (int64_t i = 2; i <= sqrt_n; i++) {
        if (!is_composite[i]) {
            small_primes[small_count++] = (int32_t)i;
            if (i * i <= sqrt_n) {
                for (int64_t j = i * i; j <= sqrt_n; j += i) is_composite[j] = 1;
            }
        }
    }
    free(is_composite);

    /* Trigger prime powers p^e with p <= sqrt(N). */
    typedef struct { int64_t p; uint64_t q; } Trigger;
    Trigger triggers[256];
    int trigger_count = 0;
    for (int64_t i = 0; i < small_count; i++) {
        int64_t p = small_primes[i];
        if (p == 2017) continue;
        int ord = order_mod_2017(p);
        if (ord == 1) continue;
        uint64_t q = (uint64_t)p;
        for (int e = 1; q <= (uint64_t)N; e++) {
            if ((e + 1) % ord == 0) {
                triggers[trigger_count].p = p;
                triggers[trigger_count].q = q;
                trigger_count++;
            }
            if (q > (uint64_t)N / (uint64_t)p) break;
            q *= (uint64_t)p;
        }
    }

    /* Large primes p = -1 (mod 2017), by sieving that residue class. */
    uint64_t *large_primes = NULL;
    int64_t large_count = 0, large_capacity = 0;
    if (N > sqrt_n) {
        int64_t kmax = (N - 2016) / 2017;
        char *candidate_composite = (char *)calloc((size_t)kmax + 1, 1);
        for (int64_t i = 0; i < small_count; i++) {
            int64_t q = small_primes[i];
            if (q == 2017) continue;
            int64_t inv = modpow64(2017 % q, q - 2, q);
            int64_t k0 = ((-(2016 % q) + q) % q) * inv % q;
            for (int64_t k = k0; k <= kmax; k += q) {
                uint64_t number = 2017ULL * (uint64_t)k + 2016ULL;
                if (number > (uint64_t)q) candidate_composite[k] = 1;
            }
        }
        for (int64_t k = 0; k <= kmax; k++) {
            if (candidate_composite[k]) continue;
            uint64_t number = 2017ULL * (uint64_t)k + 2016ULL;
            if (number <= (uint64_t)sqrt_n) continue;
            if (large_count == large_capacity) {
                large_capacity = large_capacity ? large_capacity * 2 : 1024;
                large_primes = (uint64_t *)realloc(
                    large_primes, (size_t)large_capacity * sizeof(uint64_t));
            }
            large_primes[large_count++] = number;
        }
        free(candidate_composite);
    }
    free(small_primes);

    const uint64_t block_size = 1ULL << 30;
    uint8_t *bits = (uint8_t *)malloc((size_t)(block_size / 8));
    u128 total = 0;
    /* First large prime above the block size, for the cofactor split. */
    int64_t split = 0;
    while (split < large_count && large_primes[split] <= block_size) split++;
    for (uint64_t L = 1; L <= (uint64_t)N; L += block_size) {
        uint64_t R = L + block_size - 1;
        if (R > (uint64_t)N) R = (uint64_t)N;
        memset(bits, 0, (size_t)(block_size / 8));
        for (int64_t i = 0; i < split; i++) {
            uint64_t p = large_primes[i];
            uint64_t multiple = (L + p - 1) / p * p;
            for (; multiple <= R; multiple += p) {
                uint64_t index = multiple - L;
                bits[index >> 3] |= (uint8_t)(1u << (index & 7));
            }
        }
        for (uint64_t m = 1; m * (block_size + 1) <= R; m++) {
            uint64_t p_low = (L + m - 1) / m;
            if (p_low <= block_size) p_low = block_size + 1;
            uint64_t p_high = R / m;
            int64_t lo = split, hi = large_count;
            while (lo < hi) {
                int64_t mid = lo + (hi - lo) / 2;
                if (large_primes[mid] < p_low) lo = mid + 1;
                else hi = mid;
            }
            for (int64_t i = lo; i < large_count && large_primes[i] <= p_high; i++) {
                uint64_t index = large_primes[i] * m - L;
                bits[index >> 3] |= (uint8_t)(1u << (index & 7));
            }
        }
        for (int i = 0; i < trigger_count; i++) {
            uint64_t q = triggers[i].q;
            uint64_t qp = q * (uint64_t)triggers[i].p;
            uint64_t multiple = (L + q - 1) / q * q;
            for (; multiple <= R; multiple += q) {
                if (multiple % qp != 0) {
                    uint64_t index = multiple - L;
                    bits[index >> 3] |= (uint8_t)(1u << (index & 7));
                }
            }
        }
        uint64_t words = (R - L + 64) / 64;
        uint64_t *word_bits = (uint64_t *)bits;
        for (uint64_t w = 0; w < words; w++) {
            uint64_t word = word_bits[w];
            while (word) {
                int bit = __builtin_ctzll(word);
                uint64_t number = L + w * 64 + (uint64_t)bit;
                if (number <= R) total += number;
                word &= word - 1;
            }
        }
    }
    free(bits);
    free(large_primes);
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


def solve(n=10**11):
    tmp = tempfile.mkdtemp(prefix="pe565_")
    source = Path(tmp) / "sigma_divisibility.c"
    library = Path(tmp) / "sigma_divisibility.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.sigma_divisibility_sum.argtypes = [ctypes.c_int64]
    lib.sigma_divisibility_sum.restype = ctypes.c_char_p
    return int(lib.sigma_divisibility_sum(n).decode())


if __name__ == "__main__":
    print(solve())

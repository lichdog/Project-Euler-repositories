"""Fractional parts of powers, summed over odd exponents.

https://projecteuler.net/problem=850

For odd k, pairing i with n-i gives f_k(n) = (n - Z_k(n))/2 where
Z_k(n) counts i <= n with n | i^k.  If n = prod p^e then
Z_k(n) = prod p^(e - ceil(e/k)), a multiplicative function whose Dirichlet
convolution form Z_k = 1 * h_k has h_k supported on powerful numbers.
Hence sum_{n<=N} Z_k(n) = sum_m h_k(m) floor(N/m) over powerful m.
For k > 45 every exponent e occurring below N = 33557799775533 satisfies
ceil(e/k) = 1, so all large odd k share the same h; the finitely many odd
k <= 45 differ only at prime exponents e > k.  A C helper depth-first
searches the powerful numbers up to N maintaining h values modulo
2*977676779 (the factor 2 lets us recover floor(S(N)) modulo 977676779
from 2S(N)).

Answer: 878255725
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const uint64_t MOD = 977676779ULL;
static const uint64_t MOD2 = 2 * 977676779ULL;
static uint64_t N;
static int *primes, nprimes;
static int finite_k[22], nfinite;
static uint64_t large_count;
static uint64_t dfs_sum;

static inline uint64_t mulmod(uint64_t a, uint64_t b) {
    return (a * b) % MOD2;
}

static void dfs(int start, uint64_t m, uint64_t h_common, int e_max,
                uint64_t *h_finite) {
    if (m > 1) {
        uint64_t common_count = large_count;
        uint64_t total_h = 0;
        for (int j = 0; j < nfinite; j++) {
            if (finite_k[j] >= e_max) common_count++;
            else total_h = (total_h + h_finite[j]) % MOD2;
        }
        total_h = (total_h + mulmod(common_count % MOD2, h_common)) % MOD2;
        dfs_sum = (dfs_sum + mulmod((N / m) % MOD2, total_h)) % MOD2;
    }
    for (int i = start; i < nprimes; i++) {
        uint64_t p = primes[i];
        if (p * p > N / m) break;
        uint64_t p_pow = p * p;
        for (int e = 2; p_pow <= N / m; e++) {
            uint64_t factor_common = 1;
            for (int t = 0; t < e - 2; t++) factor_common *= p;
            factor_common = mulmod(factor_common % MOD2, (p - 1) % MOD2);
            uint64_t new_h = mulmod(h_common, factor_common);
            int new_e_max = e_max > e ? e_max : e;
            uint64_t new_h_finite[22];
            uint64_t *ptr = NULL;
            if (new_e_max > 3) {
                ptr = new_h_finite;
                for (int j = 0; j < nfinite; j++) {
                    int k = finite_k[j];
                    uint64_t factor;
                    if (k >= e) {
                        factor = factor_common;
                    } else if (e % k == 1) {
                        factor = 0;
                    } else {
                        int expn = e - (e + k - 1) / k - 1;
                        uint64_t pw = 1;
                        for (int t = 0; t < expn; t++) pw *= p;
                        factor = mulmod(pw % MOD2, (p - 1) % MOD2);
                    }
                    uint64_t prev = (e_max > 3) ? h_finite[j] : h_common;
                    new_h_finite[j] = mulmod(prev, factor);
                }
            }
            dfs(i + 1, m * p_pow, new_h, new_e_max, ptr);
            if (p_pow > N / m / p) break;
            p_pow *= p;
        }
    }
}

int main(int argc, char **argv) {
    N = strtoull(argv[1], NULL, 10);
    uint64_t odd_count = (N + 1) / 2;
    nfinite = 0;
    for (int k = 3; k <= 45 && k <= (long long)N; k += 2)
        finite_k[nfinite++] = k;
    large_count = odd_count - 1 - nfinite;
    /* sieve primes up to sqrt(N) */
    uint64_t lim = 1;
    while ((lim + 1) * (lim + 1) <= N) lim++;
    char *is_composite = calloc(lim + 1, 1);
    primes = malloc((lim + 1) * sizeof(int));
    nprimes = 0;
    for (uint64_t i = 2; i <= lim; i++) {
        if (!is_composite[i]) {
            primes[nprimes++] = (int)i;
            if (i * i <= lim)
                for (uint64_t j = i * i; j <= lim; j += i) is_composite[j] = 1;
        }
    }
    dfs_sum = 0;
    dfs(0, 1, 1, 0, NULL);
    unsigned __int128 tri = (unsigned __int128)N * (N + 1) / 2;
    uint64_t first = mulmod(odd_count % MOD2, (uint64_t)(tri % MOD2));
    uint64_t base = mulmod(odd_count % MOD2, N % MOD2);
    int64_t r = (int64_t)first - (int64_t)base - (int64_t)dfs_sum;
    r %= (int64_t)MOD2;
    if (r < 0) r += MOD2;
    uint64_t ans = ((uint64_t)r - ((uint64_t)r & 1)) / 2 % MOD;
    printf("%llu\n", (unsigned long long)ans);
    return 0;
}
"""


def floor_s(n, exe):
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
        assert floor_s(10, exe) == 100
        assert floor_s(1000, exe) == 123687804
        ans = floor_s(33557799775533, exe)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

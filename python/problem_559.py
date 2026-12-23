"""Problem 559: Sum over block sizes of permuted-matrix counts with prescribed column ascents.
https://projecteuler.net/problem=559
Approach: Inclusion-exclusion over block-boundary ascents merges blocks into superblocks; for each block size k the merged-block compositions are a one-dimensional DP whose part weights are -(1/s!)^n.  The DP over all k is compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

MOD = 1_000_000_123

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>

int64_t permuted_matrices(const int64_t *a, int64_t n, int64_t fact_n_pow) {
    const int64_t MOD = 1000000123LL;
    int64_t *dp = (int64_t *)malloc((size_t)(n + 1) * sizeof(int64_t));
    int64_t total = 0;
    for (int64_t k = 1; k <= n; k++) {
        int64_t m = n / k;  /* dp[i] covers total size i*k */
        dp[0] = 1;
        for (int64_t i = 1; i <= m; i++) {
            unsigned __int128 sum = 0;
            for (int64_t j = 1; j <= i; j++) {
                sum += (unsigned __int128)(uint64_t)a[j * k] *
                       (uint64_t)dp[i - j];
            }
            dp[i] = (int64_t)(sum % (unsigned __int128)MOD);
        }
        unsigned __int128 sum = 0;
        for (int64_t i = 0; i * k < n; i++) {
            sum += (unsigned __int128)(uint64_t)dp[i] *
                   (uint64_t)a[n - i * k];
        }
        int64_t term = (int64_t)(sum % (unsigned __int128)MOD);
        term = term * fact_n_pow % MOD;
        int64_t blocks = (n + k - 1) / k;
        if (blocks % 2) total -= term;
        else total += term;
        total %= MOD;
    }
    free(dp);
    total %= MOD;
    if (total < 0) total += MOD;
    return total;
}
"""


def solve(n=50_000):
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    weights = [0] + [MOD - pow(inv_fact[s], n, MOD) for s in range(1, n + 1)]
    tmp = tempfile.mkdtemp(prefix="pe559_")
    source = Path(tmp) / "permuted_matrices.c"
    library = Path(tmp) / "permuted_matrices.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.permuted_matrices.argtypes = [
        ctypes.POINTER(ctypes.c_int64),
        ctypes.c_int64,
        ctypes.c_int64,
    ]
    lib.permuted_matrices.restype = ctypes.c_int64
    array = (ctypes.c_int64 * len(weights))(*weights)
    return lib.permuted_matrices(array, n, pow(fact[n], n, MOD))


if __name__ == "__main__":
    print(solve())

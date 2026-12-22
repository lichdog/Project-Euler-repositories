"""Problem 337: Number of totient stairstep sequences up to twenty million, modulo 10^8.
https://projecteuler.net/problem=337
Approach: DP over the last term; the number ending at x is a Fenwick-tree query over totients of earlier terms minus a prefix sum.  The sieve and DP loop over 2*10^7 terms are compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>

int64_t stairstep(int64_t N) {
    const int64_t MOD = 100000000LL;
    int32_t *phi = (int32_t*)malloc((size_t)(N + 1) * sizeof(int32_t));
    int32_t *bit = (int32_t*)calloc((size_t)(N + 2), sizeof(int32_t));
    int32_t *pref = (int32_t*)calloc((size_t)(N + 1), sizeof(int32_t));
    for (int64_t i = 0; i <= N; i++) phi[i] = (int32_t)i;
    for (int64_t i = 2; i <= N; i++) {
        if (phi[i] == i) {
            for (int64_t j = i; j <= N; j += i) phi[j] -= phi[j] / (int32_t)i;
        }
    }
    int64_t total = 0;
    for (int64_t x = 6; x <= N; x++) {
        int64_t dp;
        if (x == 6) {
            dp = 1;
        } else {
            int64_t idx = phi[x];
            int64_t sum = 0;
            while (idx > 0) {
                sum += bit[idx];
                idx -= idx & -idx;
            }
            dp = (sum - pref[phi[x]]) % MOD;
            if (dp < 0) dp += MOD;
        }
        total += dp;
        if (total >= MOD) total -= MOD;
        int64_t pref_x = pref[x - 1] + dp;
        if (pref_x >= MOD) pref_x -= MOD;
        pref[x] = (int32_t)pref_x;
        int64_t idx = (int64_t)phi[x] + 1;
        while (idx <= N + 1) {
            int64_t value = bit[idx] + dp;
            if (value >= MOD) value -= MOD;
            bit[idx] = (int32_t)value;
            idx += idx & -idx;
        }
    }
    free(phi);
    free(bit);
    free(pref);
    return total;
}
"""


def load_library():
    tmp = tempfile.mkdtemp(prefix="pe337_")
    source = Path(tmp) / "stairstep.c"
    library = Path(tmp) / "stairstep.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.stairstep.argtypes = [ctypes.c_int64]
    lib.stairstep.restype = ctypes.c_int64
    return lib


def solve():
    return load_library().stairstep(20_000_000)


if __name__ == "__main__":
    print(solve())

"""Problem 558: Sum of term counts in irrational-base representations of squares up to 5,000,000^2.
https://projecteuler.net/problem=558
Approach: The representation is forced greedily from the largest exponent down, since the tail below any exponent sums to less than that power; remainders are tracked in 160-bit fixed point (powers computed to 80 digits) so the tiny final terms are decided exactly, with the greedy loop compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

from mpmath import findroot, mp, mpf

C_SOURCE = r"""
#include <stdint.h>

int64_t sum_w(int64_t m, const uint64_t *powers, int64_t kmin, int64_t kmax) {
    int64_t total = 0;
    for (int64_t j = 1; j <= m; j++) {
        uint64_t n = (uint64_t)j * (uint64_t)j;
        unsigned __int128 hi = (unsigned __int128)n << 32;
        unsigned __int128 lo = 0;
        int64_t count = 0;
        int64_t k = kmax;
        const uint64_t *p = powers + (k - kmin) * 4;
        while (k >= kmin) {
            unsigned __int128 phi = ((unsigned __int128)p[3] << 64) | p[2];
            unsigned __int128 plo = ((unsigned __int128)p[1] << 64) | p[0];
            if (hi > phi || (hi == phi && lo >= plo)) {
                unsigned __int128 old_lo = lo;
                lo -= plo;
                hi -= phi + (old_lo < plo);
                count++;
                k -= 3;
                p -= 12;
                if (!hi && lo < 1000000) break;
            } else {
                k--;
                p -= 4;
            }
        }
        if (hi || lo >= 1000000) return -j;
        total += count;
    }
    return total;
}
"""


def solve(m=5_000_000):
    mp.dps = 80
    r = findroot(lambda x: x**3 - x**2 - 1, mpf("1.46557"))
    kmin, kmax = -220, 90
    flat = []
    for k in range(kmin, kmax + 1):
        value = int((r**k) * (mpf(2) ** 160))
        flat.extend((value >> (64 * i)) & ((1 << 64) - 1) for i in range(4))
    tmp = tempfile.mkdtemp(prefix="pe558_")
    source = Path(tmp) / "irrational_base.c"
    library = Path(tmp) / "irrational_base.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.sum_w.argtypes = [
        ctypes.c_int64,
        ctypes.POINTER(ctypes.c_uint64),
        ctypes.c_int64,
        ctypes.c_int64,
    ]
    lib.sum_w.restype = ctypes.c_int64
    powers = (ctypes.c_uint64 * len(flat))(*flat)
    return lib.sum_w(m, powers, kmin, kmax)


if __name__ == "__main__":
    print(solve())

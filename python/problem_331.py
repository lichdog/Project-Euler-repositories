"""Problem 331: Sum of minimum cross-flip counts for circular boards of sizes 2^i-i.
https://projecteuler.net/problem=331
Approach: For even board size the flip pattern is forced by row parities of black cells; counting those parities over the annulus gives the total.  Odd sizes in the sum are unsolvable except the smallest, which is checked directly.  The annulus count is a tight loop over up to about 10^9 rows, compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

static int64_t ceil_sqrt_int64(int64_t z) {
    int64_t r = (int64_t)sqrt((double)z);
    while ((r + 1) * (r + 1) <= z) r++;
    while (r * r > z) r--;
    return (r * r == z) ? r : r + 1;
}

int64_t even_T(int64_t N) {
    unsigned char *p = (unsigned char*)malloc((size_t)N);
    int64_t k = 0;
    int64_t total_black = 0;
    #pragma omp parallel for reduction(+:k,total_black) schedule(static)
    for (int64_t x = 0; x < N; x++) {
        int64_t A = ceil_sqrt_int64(N * N - x * x);
        int64_t B = (x < N - 1) ? ceil_sqrt_int64((N - 1) * (N - 1) - x * x) : 0;
        int64_t c = A - B;
        p[x] = (unsigned char)(c & 1LL);
        k += p[x];
        total_black += c;
    }
    int64_t same = 0;
    #pragma omp parallel for reduction(+:same) schedule(static)
    for (int64_t x = 0; x < N; x++) {
        int64_t A = ceil_sqrt_int64(N * N - x * x);
        if (A <= x + 1) continue;
        int64_t B = ceil_sqrt_int64((N - 1) * (N - 1) - x * x);
        int64_t start = B > x + 1 ? B : x + 1;
        for (int64_t y = start; y < A; y++) {
            if (p[y] == p[x]) same++;
        }
    }
    free(p);
    int64_t diagonal_same = 0;
    /* Diagonal black cells have x=y and p_x=p_y automatically; they are
       counted in B_same but not in same (which counts x<y only). */
    int64_t diag_start = (int64_t)(N / 1.4142135623730951) - 2;
    if (diag_start < 0) diag_start = 0;
    for (int64_t x = diag_start; x < N && x < diag_start + 5; x++) {
        int64_t A = ceil_sqrt_int64(N * N - x * x);
        int64_t B = (x < N - 1) ? ceil_sqrt_int64((N - 1) * (N - 1) - x * x) : 0;
        if (B <= x && x < A) diagonal_same++;
    }
    int64_t B_same = 2 * same + diagonal_same;
    return 2 * k * (N - k) + 2 * B_same - total_black;
}
"""


def load_library():
    tmp = tempfile.mkdtemp(prefix="pe331_")
    source = Path(tmp) / "even_t.c"
    library = Path(tmp) / "even_t.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-fopenmp", "-shared", "-fPIC", str(source), "-o", str(library), "-lm"],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.even_T.argtypes = [ctypes.c_int64]
    lib.even_T.restype = ctypes.c_int64
    return lib


def solve():
    lib = load_library()
    total = 3  # T(5), the i=3 term
    for i in range(4, 32, 2):
        total += lib.even_T(2**i - i)
    return total


if __name__ == "__main__":
    print(solve())

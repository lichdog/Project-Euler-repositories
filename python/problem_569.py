"""Problem 569: Total visible previous peaks over the first 2,500,000 prime-mountain peaks.
https://projecteuler.net/problem=569
Approach: A previous peak is visible exactly when its slope from the current peak is a new minimum scanning backwards; the scan stops early once the best slope is no larger than both the slope to an earlier peak and that peak's own minimum slope, since every farther slope is a weighted average of the two.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <math.h>

int64_t visible_peak_total(int64_t K) {
    int64_t need = 2 * K;
    double n = (double)need;
    int64_t limit = need < 100 ? 10000
        : (int64_t)(n * (log(n) + log(log(n)) + 1.0)) + 100;
    char *composite = (char *)calloc((size_t)limit + 1, 1);
    int32_t *primes = (int32_t *)malloc((size_t)(need + 10) * sizeof(int32_t));
    int64_t prime_count = 0;
    for (int64_t i = 2; i <= limit && prime_count < need; i++) {
        if (!composite[i]) {
            primes[prime_count++] = (int32_t)i;
            if (i * i <= limit) {
                for (int64_t j = i * i; j <= limit; j += i) composite[j] = 1;
            }
        }
    }
    free(composite);
    int64_t *X = (int64_t *)malloc((size_t)(K + 2) * sizeof(int64_t));
    int64_t *Y = (int64_t *)malloc((size_t)(K + 2) * sizeof(int64_t));
    int64_t *min_num = (int64_t *)malloc((size_t)(K + 2) * sizeof(int64_t));
    int64_t *min_den = (int64_t *)malloc((size_t)(K + 2) * sizeof(int64_t));
    int64_t x = 0, y = 0;
    for (int64_t k = 1; k <= K; k++) {
        if (k > 1) {
            x += primes[2 * k - 3];
            y -= primes[2 * k - 3];
        }
        x += primes[2 * k - 2];
        y += primes[2 * k - 2];
        X[k] = x;
        Y[k] = y;
    }
    free(primes);
    int64_t total = 0;
    for (int64_t k = 2; k <= K; k++) {
        int64_t count = 0;
        int64_t best_num = 0, best_den = 1;
        double best_slope = 1e100;
        int64_t scanned = 0;
        for (int64_t j = k - 1; j >= 1; j--) {
            if (count > 0 && j >= 2 && (scanned & 15) == 0) {
                __int128 left = (__int128)best_num * (X[k] - X[j]);
                __int128 right = (__int128)(Y[k] - Y[j]) * best_den;
                if (left <= right) {
                    __int128 left2 = (__int128)best_num * min_den[j];
                    __int128 right2 = (__int128)min_num[j] * best_den;
                    if (left2 <= right2) break;
                }
            }
            scanned++;
            int64_t num = Y[k] - Y[j];
            int64_t den = X[k] - X[j];
            double slope = (double)num / (double)den;
            if (slope < best_slope + 1e-18 &&
                (count == 0 ||
                 (__int128)num * best_den < (__int128)best_num * den)) {
                count++;
                best_num = num;
                best_den = den;
                best_slope = slope;
            }
        }
        min_num[k] = best_num;
        min_den[k] = best_den;
        total += count;
    }
    free(X);
    free(Y);
    free(min_num);
    free(min_den);
    return total;
}
"""


def solve(k=2_500_000):
    tmp = tempfile.mkdtemp(prefix="pe569_")
    source = Path(tmp) / "visible_peaks.c"
    library = Path(tmp) / "visible_peaks.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library), "-lm"],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.visible_peak_total.argtypes = [ctypes.c_int64]
    lib.visible_peak_total.restype = ctypes.c_int64
    return lib.visible_peak_total(k)


if __name__ == "__main__":
    print(solve())

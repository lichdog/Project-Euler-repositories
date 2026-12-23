"""Problem 557: Sum of total areas over integral triangle-cutting quadruples up to 10000.
https://projecteuler.net/problem=557
Approach: With u=a+b and v=a+c the area relations reduce to 1/a+1/T=1/u+1/v, so quadruples are pairs of denominator pairs with the same reciprocal sum; all pairs up to the limit are bucketed by the reduced numerator of that sum and matched within buckets in compiled code.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>

static int igcd(int a, int b) {
    while (b) {
        int t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int compare64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a;
    uint64_t y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

int64_t cutting_triangles_sum(int64_t limit) {
    int n = (int)limit;
    int bucket_count = 2 * n + 1;
    uint64_t **buckets = (uint64_t **)calloc(bucket_count, sizeof(uint64_t *));
    int *counts = (int *)calloc(bucket_count, sizeof(int));
    int *capacities = (int *)calloc(bucket_count, sizeof(int));
    for (int x = 1; x <= n; x++) {
        for (int y = x; y <= n; y++) {
            int d = igcd(x, y);
            int x1 = x / d, y1 = y / d;
            int s = x1 + y1;
            int g2 = igcd(s, d);
            int numerator = s / g2;
            int denominator = d * x1 * y1 / g2;
            uint64_t entry = ((uint64_t)denominator << 28) |
                             ((uint64_t)x << 14) | (uint64_t)y;
            if (counts[numerator] == capacities[numerator]) {
                capacities[numerator] =
                    capacities[numerator] ? capacities[numerator] * 2 : 256;
                buckets[numerator] = (uint64_t *)realloc(
                    buckets[numerator],
                    (size_t)capacities[numerator] * sizeof(uint64_t));
            }
            buckets[numerator][counts[numerator]++] = entry;
        }
    }
    int64_t total = 0;
    for (int numerator = 1; numerator < bucket_count; numerator++) {
        if (!counts[numerator]) continue;
        qsort(buckets[numerator], counts[numerator], sizeof(uint64_t),
              compare64);
        int i = 0;
        while (i < counts[numerator]) {
            int j = i + 1;
            while (j < counts[numerator] &&
                   (buckets[numerator][j] >> 28) ==
                       (buckets[numerator][i] >> 28)) {
                j++;
            }
            for (int p = i; p < j; p++) {
                for (int q = p + 1; q < j; q++) {
                    int x1 = (int)((buckets[numerator][p] >> 14) & 16383);
                    int y1 = (int)(buckets[numerator][p] & 16383);
                    int x2 = (int)((buckets[numerator][q] >> 14) & 16383);
                    int y2 = (int)(buckets[numerator][q] & 16383);
                    int a = x1 < x2 ? x1 : x2;
                    int T = y1 > y2 ? y1 : y2;
                    int u = x1 > x2 ? x1 : x2;
                    int v = y1 < y2 ? y1 : y2;
                    if (a < u && u <= v && v < T && T + a - u - v > 0) {
                        total += T;
                    }
                }
            }
            i = j;
        }
        free(buckets[numerator]);
    }
    free(buckets);
    free(counts);
    free(capacities);
    return total;
}
"""


def solve(n=10000):
    tmp = tempfile.mkdtemp(prefix="pe557_")
    source = Path(tmp) / "cutting_triangles.c"
    library = Path(tmp) / "cutting_triangles.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.cutting_triangles_sum.argtypes = [ctypes.c_int64]
    lib.cutting_triangles_sum.restype = ctypes.c_int64
    return lib.cutting_triangles_sum(n)


if __name__ == "__main__":
    print(solve())

"""Problem 563: Sum of minimal areas manufacturable in exactly n variants, for n=2..100.
https://projecteuler.net/problem=563
Approach: Manufacturable side lengths are exactly the 23-smooth numbers, so an area is determined by exponents of the primes up to 23 and its variants are divisors in a short interval below its square root; enumerating all exponent vectors with log area at most 36 and counting variants by a meet-in-the-middle divisor split finds every minimum.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static const int primes[9] = {2, 3, 5, 7, 11, 13, 17, 19, 23};
static double log_prime[9];
static double log_int[128];
static double best_log[101];
static double prefix_max_best[101];
static int64_t best_area[101];
static double s1arr[200000], s2arr[200000];

static int compare_double(const void *a, const void *b) {
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}

static int variant_count(int e[9]) {
    int order[9] = {0, 1, 2, 3, 4, 5, 6, 7, 8};
    for (int i = 0; i < 9; i++) {
        for (int j = i + 1; j < 9; j++) {
            if (e[order[j]] > e[order[i]]) {
                int t = order[i]; order[i] = order[j]; order[j] = t;
            }
        }
    }
    int group[9];
    double group_log[2] = {0, 0};
    for (int i = 0; i < 9; i++) {
        int idx = order[i];
        int g = group_log[0] <= group_log[1] ? 0 : 1;
        group[idx] = g;
        group_log[g] += log_int[e[idx] + 1];
    }
    int n1 = 1, n2 = 1;
    s1arr[0] = 0;
    s2arr[0] = 0;
    for (int i = 0; i < 9; i++) {
        if (e[i] == 0) continue;
        double *arr = group[i] == 0 ? s1arr : s2arr;
        int n = group[i] == 0 ? n1 : n2;
        for (int f = e[i]; f >= 0; f--) {
            double add = (e[i] - 2 * f) * log_prime[i];
            for (int j = 0; j < n; j++) arr[f * n + j] = arr[j] + add;
        }
        if (group[i] == 0) n1 = n * (e[i] + 1);
        else n2 = n * (e[i] + 1);
    }
    qsort(s2arr, n2, sizeof(double), compare_double);
    double width = log(1.1);
    int count = 0;
    for (int i = 0; i < n1; i++) {
        double lo = -s1arr[i], hi = width - s1arr[i];
        int a = 0, b = n2;
        while (a < b) {
            int m = (a + b) / 2;
            if (s2arr[m] < lo - 1e-12) a = m + 1;
            else b = m;
        }
        int left = a;
        b = n2;
        while (a < b) {
            int m = (a + b) / 2;
            if (s2arr[m] <= hi + 1e-12) a = m + 1;
            else b = m;
        }
        count += a - left;
    }
    return count;
}

static void update_prefix_max(void) {
    double running = 0;
    for (int n = 0; n <= 100; n++) {
        if (best_log[n] > running) running = best_log[n];
        prefix_max_best[n] = running;
    }
}

static void search(int idx, double log_area, int64_t divisor_count,
                   int max_exponent, int e[9]) {
    if (idx == 9) {
        int64_t count_upper = divisor_count / (max_exponent + 1);
        if (count_upper < 2) return;
        int capped = count_upper > 100 ? 100 : (int)count_upper;
        if (log_area >= prefix_max_best[capped]) return;
        int count = variant_count(e);
        if (count >= 2 && count <= 100 && log_area < best_log[count]) {
            __int128 area = 1;
            for (int i = 0; i < 9; i++) {
                for (int j = 0; j < e[i]; j++) area *= primes[i];
            }
            best_log[count] = log_area;
            best_area[count] = (int64_t)area;
            update_prefix_max();
        }
        return;
    }
    for (int ei = 0;; ei++) {
        double next_log = log_area + ei * log_prime[idx];
        if (next_log > 36.0) break;
        e[idx] = ei;
        search(idx + 1, next_log, divisor_count * (ei + 1),
               ei > max_exponent ? ei : max_exponent, e);
    }
    e[idx] = 0;
}

int64_t robot_welders_sum(void) {
    for (int i = 0; i < 9; i++) log_prime[i] = log(primes[i]);
    for (int i = 1; i < 128; i++) log_int[i] = log(i);
    for (int n = 0; n <= 100; n++) {
        best_log[n] = 1e100;
        best_area[n] = 0;
    }
    best_log[0] = best_log[1] = 0;
    update_prefix_max();
    int e[9] = {0};
    search(0, 0, 1, 0, e);
    int64_t total = 0;
    for (int n = 2; n <= 100; n++) total += best_area[n];
    return total;
}
"""


def solve():
    tmp = tempfile.mkdtemp(prefix="pe563_")
    source = Path(tmp) / "robot_welders.c"
    library = Path(tmp) / "robot_welders.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library), "-lm"],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.robot_welders_sum.argtypes = []
    lib.robot_welders_sum.restype = ctypes.c_int64
    return lib.robot_welders_sum()


if __name__ == "__main__":
    print(solve())

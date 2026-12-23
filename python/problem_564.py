"""Problem 564: Expected maximal polygon area over random integer side-length splits.
https://projecteuler.net/problem=564
Approach: Group splits by their side-length multiset (partitions of the excess over 1), weight each type by its multinomial probability, and compute the maximal area from the cyclic-polygon circumradius equation; the enumeration and evaluations are compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

static double log_fact[100];
static int cur_lengths[64];
static int cur_counts[64];
static double total_area;
static int current_n;
static double current_log_total;

static double type_area(const int *lengths, const int *counts, int depth, int n) {
    const double PI = acos(-1.0);
    int lmax = lengths[depth - 1];
    double s_others = -PI / 2.0;
    for (int i = 0; i < depth; i++) {
        s_others += counts[i] * asin((double)lengths[i] / lmax);
    }
    int outside = s_others < PI / 2.0 - 1e-15;
    double lo = lmax / 2.0;
    double hi = (2.0 * n - 3.0) / 4.0;
    if (hi <= lo) hi = lo * 1.0000001 + 1e-12;
    if (outside) {
        for (;;) {
            double f = 0.0;
            for (int i = 0; i < depth; i++) {
                int coeff = counts[i] - (lengths[i] == lmax ? 2 : 0);
                f += coeff * asin(lengths[i] / (2.0 * hi));
            }
            if (f > 0) break;
            hi *= 2.0;
        }
    }
    double radius = (2.0 * n - 3.0) / (2.0 * PI);
    if (radius <= lo) radius = lo * 1.0000001 + 1e-12;
    if (radius >= hi) radius = (lo + hi) / 2.0;
    for (int iter = 0; iter < 100; iter++) {
        double f = outside ? 0.0 : -PI;
        double fp = 0.0;
        for (int i = 0; i < depth; i++) {
            int coeff = counts[i] - (outside && lengths[i] == lmax ? 2 : 0);
            double phi = asin(lengths[i] / (2.0 * radius));
            f += coeff * phi;
            fp += coeff * (-tan(phi) / radius);
        }
        if (outside) {
            if (f > 0) hi = radius; else lo = radius;
        } else {
            if (f > 0) lo = radius; else hi = radius;
        }
        double next = radius - f / fp;
        if (!(next > lo && next < hi)) next = (lo + hi) / 2.0;
        if (fabs(next - radius) < 1e-14) { radius = next; break; }
        radius = next;
        if (hi - lo < 1e-14) break;
    }
    double area = 0.0;
    for (int i = 0; i < depth; i++) {
        int coeff = counts[i] - (outside && lengths[i] == lmax ? 2 : 0);
        double j = lengths[i];
        area += coeff * 0.5 * j * sqrt(fmax(radius * radius - j * j / 4.0, 0.0));
    }
    return area;
}

static void rec(int v, int remaining, int r, double sum_log_fact, int depth) {
    if (remaining == 0) {
        int ones = current_n - r;
        int lengths[64];
        int counts[64];
        int d = 0;
        if (ones > 0) {
            lengths[d] = 1;
            counts[d] = ones;
            d++;
        }
        for (int i = 0; i < depth; i++) {
            lengths[d] = cur_lengths[i];
            counts[d] = cur_counts[i];
            d++;
        }
        double log_weight = log_fact[current_n] - sum_log_fact -
                            log_fact[ones] - current_log_total;
        total_area += exp(log_weight) * type_area(lengths, counts, d, current_n);
        return;
    }
    if (v > remaining) return;
    for (int m = 0; m * v <= remaining; m++) {
        if (m > 0) {
            cur_lengths[depth] = v + 1;
            cur_counts[depth] = m;
        }
        rec(v + 1, remaining - m * v, r + m,
            sum_log_fact + log_fact[m], depth + (m > 0));
    }
}

double maximal_polygons(int max_n) {
    for (int i = 0; i < 100; i++) log_fact[i] = lgamma(i + 1.0);
    total_area = 0.0;
    for (int n = 3; n <= max_n; n++) {
        current_n = n;
        current_log_total = n > 3
            ? log_fact[2 * n - 4] - log_fact[n - 1] - log_fact[n - 3]
            : 0.0;
        if (n == 3) {
            int lengths[1] = {1};
            int counts[1] = {3};
            total_area += type_area(lengths, counts, 1, 3);
        } else {
            rec(1, n - 3, 0, 0.0, 0);
        }
    }
    return total_area;
}
"""


def solve(max_n=50):
    tmp = tempfile.mkdtemp(prefix="pe564_")
    source = Path(tmp) / "maximal_polygons.c"
    library = Path(tmp) / "maximal_polygons.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library), "-lm"],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.maximal_polygons.argtypes = [ctypes.c_int]
    lib.maximal_polygons.restype = ctypes.c_double
    return f"{lib.maximal_polygons(max_n):.6f}"


if __name__ == "__main__":
    print(solve())

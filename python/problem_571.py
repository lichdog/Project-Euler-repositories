"""Problem 571: Sum of the ten smallest 12-super-pandigital numbers.
https://projecteuler.net/problem=571
Approach: Search base-12 digit permutations in increasing order (then 13-digit base-12 sequences with one repeated digit), testing base 11 by a precomputed digit-mask table and the remaining bases directly; the search is compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdbool.h>
#include <string.h>

static uint16_t mask11[1771561];  /* digit masks of 6-digit base-11 blocks */
static int counts[12];
static int digits13[13];
static int found;
static int64_t total_sum;

static bool pandigital_base(uint64_t n, int b) {
    uint32_t seen = 0;
    int cnt = 0;
    while (n) {
        int d = (int)(n % (uint64_t)b);
        if (!(seen >> d & 1u)) {
            seen |= 1u << d;
            cnt++;
        }
        n /= (uint64_t)b;
    }
    return cnt == b;
}

static bool passes_lower_bases(uint64_t n) {
    for (int b = 10; b >= 2; b--) {
        if (!pandigital_base(n, b)) return false;
    }
    return true;
}

static void search12(void) {
    uint8_t a[12] = {1, 0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11};
    uint64_t powers[12];
    powers[11] = 1;
    for (int i = 10; i >= 0; i--) powers[i] = powers[i + 1] * 12;
    uint64_t n = 0;
    for (int i = 0; i < 12; i++) n += (uint64_t)a[i] * powers[i];
    for (;;) {
        uint64_t low = n % 1771561ULL;
        uint64_t high = n / 1771561ULL;
        if (high < 1771561ULL && (mask11[low] | mask11[high]) == 2047 &&
            passes_lower_bases(n)) {
            total_sum += (int64_t)n;
            if (++found >= 5) return;
        }
        int i = 10;
        while (i >= 0 && a[i] >= a[i + 1]) i--;
        if (i < 0) return;
        uint64_t old_suffix = 0;
        for (int pos = i; pos < 12; pos++) old_suffix += (uint64_t)a[pos] * powers[pos];
        int j = 11;
        while (a[j] <= a[i]) j--;
        uint8_t tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        for (int l = i + 1, r = 11; l < r; l++, r--) {
            tmp = a[l]; a[l] = a[r]; a[r] = tmp;
        }
        uint64_t new_suffix = 0;
        for (int pos = i; pos < 12; pos++) new_suffix += (uint64_t)a[pos] * powers[pos];
        n = n - old_suffix + new_suffix;
    }
}

static void dfs13(int pos, uint64_t value, int used_mask, int repeats) {
    if (found >= 10) return;
    if (pos == 13) {
        if (used_mask != 4095) return;
        uint64_t low = value % 1771561ULL;
        uint64_t rest = value / 1771561ULL;
        uint64_t mid = rest % 1771561ULL;
        uint64_t high = rest / 1771561ULL;
        uint32_t mask = mask11[low] | mask11[mid];
        if (high < 11) mask |= 1u << high;
        if (mask == 2047 && passes_lower_bases(value)) {
            total_sum += (int64_t)value;
            found++;
        }
        return;
    }
    int remaining = 13 - pos;
    int unused = 12 - __builtin_popcount((unsigned)used_mask);
    for (int d = (pos == 0 ? 1 : 0); d < 12; d++) {
        if (counts[d] >= 2) continue;
        if (counts[d] == 1 && repeats >= 1) continue;
        int new_unused = unused - (counts[d] == 0);
        if (remaining - 1 < new_unused) continue;
        counts[d]++;
        digits13[pos] = d;
        dfs13(pos + 1, value * 12 + (uint64_t)d, used_mask | (1 << d),
              repeats + (counts[d] == 2));
        counts[d]--;
        if (found >= 10) return;
    }
}

int64_t super_pandigital_sum(void) {
    for (int i = 0; i < 1771561; i++) {
        int x = i;
        uint16_t mask = 0;
        for (int k = 0; k < 6; k++) {
            mask |= (uint16_t)(1u << (x % 11));
            x /= 11;
        }
        mask11[i] = mask;
    }
    found = 0;
    total_sum = 0;
    memset(counts, 0, sizeof(counts));
    search12();
    if (found < 10) dfs13(0, 0, 0, 0);
    return total_sum;
}
"""


def solve():
    tmp = tempfile.mkdtemp(prefix="pe571_")
    source = Path(tmp) / "super_pandigital.c"
    library = Path(tmp) / "super_pandigital.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.super_pandigital_sum.argtypes = []
    lib.super_pandigital_sum.restype = ctypes.c_int64
    return lib.super_pandigital_sum()


if __name__ == "__main__":
    print(solve())

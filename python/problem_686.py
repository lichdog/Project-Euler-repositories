"""Problem 686: Exponent of the 678910th power of two beginning with digits 123.
https://projecteuler.net/problem=686
Approach: 2^j begins with L iff frac(j*log10(2)) lies in a fixed interval. The fractional parts are iterated in exact fixed-point arithmetic (scale 10^19) in an embedded C helper, tracking the distance to the interval endpoints so the accumulated rounding error (under j scaled units after j steps) can be certified smaller than every margin.
"""
import subprocess
import tempfile
import os
from decimal import Decimal, getcontext

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc, char **argv) {
    const u64 M = 10000000000000000000ull;  /* 10^19 */
    u64 step = strtoull(argv[1], 0, 10);
    u64 lo = strtoull(argv[2], 0, 10);
    u64 hi = strtoull(argv[3], 0, 10);
    long long want = atoll(argv[4]);
    u64 frac = 0;
    long long count = 0;
    long long min_margin = (long long)4e18;
    for (long long j = 0;; j++) {
        if (frac >= lo && frac < hi) {
            if (++count == want) {
                printf("%lld %lld\n", j, min_margin);
                return 0;
            }
        }
        u64 d1 = frac > lo ? frac - lo : lo - frac;
        u64 d2 = frac > hi ? frac - hi : hi - frac;
        u64 d = d1 < d2 ? d1 : d2;
        long long margin = (long long)d - j - 2;
        if (margin < min_margin) min_margin = margin;
        frac += step;
        if (frac >= M) frac -= M;
    }
}
"""

SCALE = 10 ** 19


def _scaled_log10(x):
    getcontext().prec = 50
    return int(Decimal(x).ln() / Decimal(10).ln() * SCALE)


def solve(leading=123, nth=678910):
    digits = len(str(leading))
    step = _scaled_log10(2)
    lo = _scaled_log10(leading) - (digits - 1) * SCALE
    hi = _scaled_log10(leading + 1) - (digits - 1) * SCALE
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as fh:
            fh.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe, str(step), str(lo), str(hi), str(nth)],
                             check=True, capture_output=True, text=True)
    answer, min_margin = map(int, out.stdout.split())
    # Every classification was farther from the boundary than the
    # worst-case fixed-point error, so the count is exact.
    assert min_margin > 0, min_margin
    return answer


if __name__ == "__main__":
    print(solve())

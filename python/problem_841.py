"""Shaded area of regular star polygons with Fibonacci parameters.

https://projecteuler.net/problem=841

For the star polygon {p/q} with inradius 1, alternating shading (odd winding
number) and p-fold symmetry reduce the shaded area to
    A(p,q) = |p * sum_{k=0}^{q-1} (-1)^k (tan((k+1)pi/p) - tan(k pi/p))|,
the sign of the sum being (-1)^(q+1).
The largest pair has q above 3.5 million and the alternating sum cancels
heavily, so a C helper evaluates it in 80-bit long double, writing each tangent
difference as sin(pi/p) sec(k pi/p) sec((k+1) pi/p) to avoid cancellation
and summing with Kahan compensation; the
two given examples check the formula and the precision.

Answer: 381.7860132854
"""
import subprocess
import tempfile
import os
from decimal import Decimal

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc, char **argv) {
    const long double PI = acosl(-1.0L);
    for (int arg = 1; arg + 1 < argc; arg += 2) {
        long long p = atoll(argv[arg]), q = atoll(argv[arg + 1]);
        long double sum = 0, comp = 0;
        long double sin_step = sinl(PI / p);
        long double cos_prev = 1.0L;
        for (long long k = 0; k < q; k++) {
            long double cos_next = cosl((k + 1) * PI / p);
            long double term = sin_step / (cos_prev * cos_next);
            if (k % 2) term = -term;
            long double y = term - comp;
            long double t = sum + y;
            comp = (t - sum) - y;
            sum = t;
            cos_prev = cos_next;
        }
        printf("%.15Lf\n", fabsl((long double)p * sum));
    }
    return 0;
}
"""


def areas(pairs, exe):
    args = [exe]
    for p, q in pairs:
        args += [str(p), str(q)]
    out = subprocess.run(args, capture_output=True, text=True, check=True)
    return [Decimal(line) for line in out.stdout.split()]


def solve():
    fib = [0, 1, 1]
    while len(fib) <= 36:
        fib.append(fib[-1] + fib[-2])
    pairs = [(fib[n + 1], fib[n - 1]) for n in range(3, 35)]
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src, "-lm"], check=True)
        ex = areas([(8, 3), (130021, 50008)], exe)
        assert f"{ex[0]:.10f}" == "9.9411254970"
        assert f"{ex[1]:.10f}" == "10.9210371479"
        total = sum(areas(pairs, exe))
    ans = f"{total:.10f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

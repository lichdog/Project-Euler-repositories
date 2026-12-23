"""Problem 620: Total number of planetary gear arrangements with
s + p + q <= 500.
https://projecteuler.net/problem=620
Approach: With c = s + p + q, the two p-planets and two q-planets must sit
at the mirror-image intersection points determined by the centre distance
d between the sun and ring. Eliminating the planet tooth phases from the
meshing conditions leaves one condition on d: ((s+q)A - (s+p)B)/pi must be
an integer, where A and B are the angles at the ring and sun centres in
the triangle with sides s+q, s+p, d. This expression increases strictly
with d, from -(s+p) at the degenerate end, and d is at most p+q-2*pi by
the 1cm clearance condition. Hence the count for given s, p, q is
s+p+floor of the expression at maximal d, summed by a compiled helper.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc, char **argv){
    int n = atoi(argv[1]);
    const double PI = acos(-1.0);
    long long total = 0;
    for(int s = 5; s <= n; s++){
        for(int p = 5; p <= n; p++){
            for(int q = p + 1; s + p + q <= n; q++){
                double d = p + q - 2 * PI;
                double u = s + q, v = s + p;
                double A = acos((d*d + u*u - v*v) / (2 * d * u));
                double B = acos((d*d + v*v - u*u) / (2 * d * v));
                double F = (u * A - v * B) / PI;
                total += s + p + (long long)floor(F);
            }
        }
    }
    printf("%lld\n", total);
    return 0;
}
"""


def gear_total(n):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "gears.c")
        binary = os.path.join(tmp, "gears")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(output)


def solve():
    return gear_total(500)


if __name__ == "__main__":
    print(solve())

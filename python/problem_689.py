"""Problem 689: Binary Series.
https://projecteuler.net/problem=689
Approach: The binary digits are independent fair bits. If d_1 = 1 the sum
already exceeds 0.5; otherwise we need the tail S = sum_{i>=2} d_i / i^2 to
exceed 0.5. The characteristic function of S is
phi(t) = exp(i t mu) prod_{i>=2} cos(t / (2 i^2)) with mu = E[S], and the
Gil-Pelaez inversion formula gives P(S > 0.5) as an integral of
Im(exp(-i t / 2) phi(t)) / t. A compiled helper evaluates the integral by
Simpson's rule out to t = 2000, truncating the product with a tail
correction; the result is stable well beyond the eighth decimal.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <math.h>
static double integrand(double t){
    double mu = (M_PI * M_PI / 6.0 - 1.0) / 2.0;
    if(t == 0.0) return mu - 0.5;
    /* log |prod cos(t/(2 i^2))| and sign, i = 2..I, plus tail estimate. */
    int I = 60 + (int)(6.0 * sqrt(t));
    double logmag = 0.0;
    int sign = 1;
    for(int i = 2; i <= I; i++){
        double c = cos(t / (2.0 * i * i));
        if(c < 0){ sign = -sign; c = -c; }
        logmag += log(c);
    }
    double tail = (double)I + 0.5;
    logmag -= t * t / (24.0 * tail * tail * tail);
    double mag = sign * exp(logmag);
    return sin(t * (mu - 0.5)) * mag / t;
}
int main(void){
    double T = 2000.0, h = 0.005;
    long long steps = (long long)(T / h);
    double sum = integrand(0.0) + integrand(T);
    for(long long i = 1; i < steps; i++){
        double weight = (i % 2) ? 4.0 : 2.0;
        sum += weight * integrand(i * h);
    }
    double integral = sum * h / 3.0;
    double p_tail = 0.5 + integral / M_PI;
    printf("%.12f\n", 0.5 + 0.5 * p_tail);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "binary.c")
        binary = os.path.join(tmp, "binary")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source, "-lm"],
            check=True,
        )
        output = subprocess.check_output([binary], text=True)
    return f"{float(output):.8f}"


if __name__ == "__main__":
    print(solve())

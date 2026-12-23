"""Problem 623: Number of closed lambda-terms with at most 2000 symbols,
modulo 10^9+7.
https://projecteuler.net/problem=623
Approach: In de Bruijn form, let F_d(s) count terms of size s with d bound
variables available. A term is a variable (d choices, size 1), an
abstraction (5 extra symbols, giving F_{d+1}(s-5)), or an application
(2 extra symbols, convolution of F_d with itself). Only pairs with
5d + s <= 2000 are needed; they are filled in decreasing d by a compiled
helper, and the answer is the sum of F_0(s) over s <= 2000.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MOD 1000000007LL
int main(int argc, char **argv){
    int n = atoi(argv[1]);
    int dmax = n / 5 + 1;
    int **F = malloc((dmax + 2) * sizeof(int *));
    for(int d = 0; d <= dmax + 1; d++)
        F[d] = calloc(n + 1, sizeof(int));
    for(int d = dmax; d >= 0; d--){
        int smax = n - 5 * d;
        if(smax > n) smax = n;
        for(int s = 1; s <= smax; s++){
            long long val = 0;
            if(s == 1) val += d;
            if(s >= 6) val += F[d + 1][s - 5];
            /* application: sum_{i=1}^{s-3} F_d(i) F_d(s-2-i) */
            long long acc = 0;
            int t = s - 2;
            for(int i = 1; i < t; i++){
                int j = t - i;
                if(j < 1) break;
                if(i > j) break;
                long long term = (long long)F[d][i] * F[d][j] % MOD;
                if(i == j) acc += term;
                else acc += 2 * term;
                if(acc >= (1LL << 60)) acc %= MOD;
            }
            val = (val + acc) % MOD;
            F[d][s] = (int)val;
        }
    }
    long long total = 0;
    for(int s = 1; s <= n; s++){
        total += F[0][s];
        if(total >= (1LL << 60)) total %= MOD;
    }
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def lambda_count(n):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "lambda.c")
        binary = os.path.join(tmp, "lambda")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(output)


def solve():
    return lambda_count(2000)


if __name__ == "__main__":
    print(solve())

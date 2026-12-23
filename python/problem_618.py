"""Problem 618: Last nine digits of sum_{k=2}^{24} S(F_k), where S(k) is
the sum of integers whose prime factors (with multiplicity) sum to k.
https://projecteuler.net/problem=618
Approach: The generating function is the product over primes p of
1/(1 - p x^p), since choosing exponent e for p contributes p^e to the
number and ep to the prime-factor sum. Coefficients up to F_24 = 46368
are computed modulo 10^9 by an unbounded-knapsack DP over primes in a
compiled helper.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#define MOD 1000000000LL
int main(int argc, char **argv){
    int n = atoi(argv[1]);
    long long *dp = calloc(n + 1, sizeof(long long));
    dp[0] = 1;
    char *comp = calloc(n + 1, 1);
    for(int p = 2; p <= n; p++){
        if(comp[p]) continue;
        if((long long)p * p <= n)
            for(int j = p * p; j <= n; j += p) comp[j] = 1;
        for(int k = p; k <= n; k++)
            dp[k] = (dp[k] + (long long)p * dp[k - p]) % MOD;
    }
    for(int i = 2; i < argc; i++)
        printf("%lld\n", dp[atoi(argv[i])]);
    return 0;
}
"""


def prime_factor_sums(ks):
    """S(k) modulo 10^9 for each k in ks."""
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "sums.c")
        binary = os.path.join(tmp, "sums")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output(
            [binary, str(max(ks))] + [str(k) for k in ks], text=True
        )
    return [int(line) for line in output.split()]


def solve():
    fib = [1, 1]
    while len(fib) < 24:
        fib.append(fib[-1] + fib[-2])
    total = sum(prime_factor_sums(fib[1:24])) % 10**9
    return f"{total:09d}"


if __name__ == "__main__":
    print(solve())

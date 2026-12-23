"""Problem 593: Sum of medians of sliding windows over a prime-power sequence.
https://projecteuler.net/problem=593
Approach: Sieve the first ten million primes, compute S(k) = p_k^k mod 10007
by vectorised binary exponentiation, form S2, and slide a window of size
100000 over it maintaining a frequency table and the median position in a
small compiled helper. Twice-medians are summed as integers.
"""
import math
import os
import subprocess
import tempfile

import numpy as np

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv){
    FILE *f = fopen(argv[1], "rb");
    int n = atoi(argv[2]), window = atoi(argv[3]);
    int *values = malloc(n * sizeof(int));
    if(fread(values, sizeof(int), n, f) != (size_t)n) return 1;
    fclose(f);
    static long long freq[20015];
    for(int i = 0; i < window; i++) freq[values[i]]++;
    int lower_rank = (window + 1) / 2;       /* 1-based lower median */
    int median = 0;
    long long cum = freq[0];
    while(cum < lower_rank){ median++; cum += freq[median]; }
    long long sum2 = 0;
    for(int start = 0; start + window <= n; start++){
        int upper = median;
        if(cum < lower_rank + 1)
            do { upper++; } while(freq[upper] == 0);
        if(window % 2) sum2 += 2LL * median;
        else sum2 += (long long)median + upper;
        if(start + window >= n) break;
        int out = values[start], in = values[start + window];
        freq[out]--; if(out <= median) cum--;
        freq[in]++; if(in <= median) cum++;
        while(cum < lower_rank){ median++; cum += freq[median]; }
        while(cum - freq[median] >= lower_rank){ cum -= freq[median]; median--; }
    }
    printf("%lld\n", sum2);
    return 0;
}
"""


def sequence(n):
    limit = int(n * (math.log(n) + math.log(math.log(n)))) + 10
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    primes = np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8))[:n]
    del sieve
    base = (primes % 10007).astype(np.int32)
    del primes
    exponent = np.arange(1, n + 1, dtype=np.int32)
    result = np.ones(n, dtype=np.int32)
    while exponent.max() > 0:
        mask = (exponent & 1) == 1
        result[mask] = result[mask] * base[mask] % 10007
        exponent >>= 1
        if exponent.max() > 0:
            base = base * base % 10007
    idx = np.arange(1, n + 1, dtype=np.int64) // 10000
    return (result + result[idx]).astype(np.int32)


def solve(n=10**7, window=10**5):
    values = sequence(n)
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "median.c")
        binary = os.path.join(tmp, "median")
        data = os.path.join(tmp, "values.bin")
        with open(source, "w") as f:
            f.write(C_CODE)
        values.tofile(data)
        subprocess.run(["gcc", "-O3", "-march=native", "-o", binary, source], check=True)
        output = subprocess.check_output(
            [binary, data, str(n), str(window)], text=True
        )
    sum2 = int(output)
    return f"{sum2 // 2}.{'5' if sum2 % 2 else '0'}"


if __name__ == "__main__":
    print(solve())

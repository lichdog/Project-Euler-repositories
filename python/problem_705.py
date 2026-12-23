"""Total inversion count over all divided sequences of the prime-digit string.

https://projecteuler.net/problem=705

Inversion count is a sum over pairs of positions, and the choices of
divisors at different positions are independent.  For a pair of digits
(a, b) with a before b, the fraction of divided sequences in which
this pair is inverted is w(a, b) / (c_a c_b), where c_d is the number
of divisors of d and w(a, b) counts divisor pairs x|a, y|b with x > y.
Hence, with P = prod c_{digit} over the whole string,
    F(N) = P * S / 144,
where S sums 144 w(a, b) / (c_a c_b) over all position pairs (the
factor 144 clears denominators, since c_d divides 12).  A C helper
sieves the primes below 10^8, streams their digits (skipping zeros),
maintains counts of digits seen so far to accumulate S exactly in
64 bits, and evaluates P modulo 1,000,000,007 from digit frequencies.

Answer: 480440153
"""

import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static const uint64_t MOD = 1000000007ULL;
static uint64_t powmod(uint64_t a, uint64_t e) {
    uint64_t r = 1;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
static int divisors_of[10][4];
static int ndiv[10];
static long long weight[10][10];  /* 144 * w(a,b) / (c_a c_b) */
static unsigned long long pair_sum = 0;
static unsigned long long prev_count[10] = {0};
static unsigned long long freq[10] = {0};

static void emit_digit(int b) {
    if (b == 0) return;
    for (int a = 1; a <= 9; a++)
        pair_sum += prev_count[a] * (unsigned long long)weight[a][b];
    prev_count[b]++;
    freq[b]++;
}
static unsigned long long current_F(void) {
    uint64_t P = 1;
    for (int d = 1; d <= 9; d++)
        P = P * powmod((uint64_t)ndiv[d], freq[d]) % MOD;
    uint64_t inv144 = powmod(144, MOD - 2);
    return P * (pair_sum % MOD) % MOD * inv144 % MOD;
}
int main(void) {
    for (int d = 1; d <= 9; d++) {
        ndiv[d] = 0;
        for (int x = 1; x <= d; x++)
            if (d % x == 0) divisors_of[d][ndiv[d]++] = x;
    }
    for (int a = 1; a <= 9; a++)
        for (int b = 1; b <= 9; b++) {
            int w = 0;
            for (int i = 0; i < ndiv[a]; i++)
                for (int j = 0; j < ndiv[b]; j++)
                    if (divisors_of[a][i] > divisors_of[b][j]) w++;
            weight[a][b] = 144LL * w / (ndiv[a] * ndiv[b]);
        }
    const int N = 100000000;
    const int targets[3] = {20, 50, 100000000};
    int ti = 0;
    char *composite = calloc(N / 2, 1);
    for (int i = 3; (long long)i * i < N; i += 2)
        if (!composite[i / 2])
            for (int j = i * i; j < N; j += 2 * i) composite[j / 2] = 1;
    emit_digit(2);
    for (int p = 3; p < N; p += 2) {
        while (ti < 3 && p >= targets[ti]) {
            printf("%llu\n", current_F());
            ti++;
        }
        if (composite[p / 2]) continue;
        int rev[8], len = 0, tmp = p;
        while (tmp > 0) { rev[len++] = tmp % 10; tmp /= 10; }
        for (int i = len - 1; i >= 0; i--) emit_digit(rev[i]);
    }
    while (ti < 3) {
        printf("%llu\n", current_F());
        ti++;
    }
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], capture_output=True, text=True, check=True)
    values = [int(x) for x in out.stdout.split()]
    assert values[0] == 3312
    assert values[1] == 338079744
    return values[2]


if __name__ == "__main__":
    print(solve())

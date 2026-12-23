"""Problem 967: Count of integers up to 10^18 whose distinct prime factors not exceeding 120 sum to a multiple of 3.
Approach: A roots-of-unity filter reduces the count to a Dirichlet convolution over squarefree 120-smooth integers: with omega a primitive cube root of unity, the relevant summatory function is sum_d c_d floor(N/d) over subsets d of the primes up to 120 (the prime 3 drops out), where c_d is tracked exactly in the ring Z[omega]. An embedded C helper enumerates the roughly 7*10^7 subsets with d <= N by depth-first search, accumulating in 128-bit integers.
Answer: 357591131712034236
Link: https://projecteuler.net/problem=967
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>

static unsigned long long N;
static int primes[64];
static int nprimes;
static __int128 sum_alpha, sum_beta;

/* c = alpha + beta*omega, omega^2 + omega + 1 = 0.
   Multiplying by -(1 - omega)  [prime = 1 mod 3]: (a,b) -> (-a-b, a-2b).
   Multiplying by -(1 - omega^2) [prime = 2 mod 3]: (a,b) -> (-2a+b, -a-b). */
static void dfs(int start, unsigned long long d, long long alpha, long long beta) {
    unsigned long long q = N / d;
    sum_alpha += (__int128)alpha * q;
    sum_beta += (__int128)beta * q;
    for (int i = start; i < nprimes; i++) {
        unsigned long long p = (unsigned long long)primes[i];
        if (p > N / d) break;
        long long na, nb;
        if (p % 3 == 1) { na = -alpha - beta; nb = alpha - 2 * beta; }
        else { na = -2 * alpha + beta; nb = -alpha - beta; }
        dfs(i + 1, d * p, na, nb);
    }
}

int main(int argc, char **argv) {
    N = strtoull(argv[1], NULL, 10);
    int B = atoi(argv[2]);
    for (int p = 2; p <= B; p++) {
        int is_prime = 1;
        for (int d = 2; d * d <= p; d++) if (p % d == 0) is_prime = 0;
        if (is_prime && p != 3) primes[nprimes++] = p;
    }
    dfs(0, 1, 1, 0);
    /* F = (N + 2*Re(S)) / 3 with S = sum_alpha + sum_beta*omega,
       Re(S) = sum_alpha - sum_beta/2. */
    __int128 answer = ((__int128)N + 2 * sum_alpha - sum_beta) / 3;
    char buf[64];
    int pos = 0;
    if (answer == 0) buf[pos++] = '0';
    char rev[64];
    int rpos = 0;
    while (answer > 0) {
        rev[rpos++] = '0' + (int)(answer % 10);
        answer /= 10;
    }
    while (rpos > 0) buf[pos++] = rev[--rpos];
    buf[pos] = '\0';
    printf("%s\n", buf);
    return 0;
}
"""


def count_trivisible(n, b):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run(
            [exe, str(n), str(b)], check=True, capture_output=True, text=True
        )
    return int(out.stdout.strip())


def solve():
    return count_trivisible(10**18, 120)


if __name__ == "__main__":
    print(solve())

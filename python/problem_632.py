"""Problem 632: Square prime factors up to 10^16.
https://projecteuler.net/problem=632
Approach: Let a_j = sum over squarefree m with omega(m) = j of
floor(N / m^2), the count of integers up to N divisible by m^2 summed over
such m.  Inclusion-exclusion over the set of square prime factors gives
C_k(N) = sum_{j>=k} (-1)^(j-k) C(j, k) a_j.  A compiled DFS enumerates
squarefree m up to 10^8 (about 6*10^7 of them) accumulating a_j, and the
answer is the product of the non-zero C_k modulo 10^9+7.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static long long N;
static int *primes;
static int pi;
static long long a[16];
static void dfs(int start, long long m, int omega) {
    a[omega] += N / (m * m);
    for (int i = start; i < pi; i++) {
        long long p = primes[i];
        if (m > 100000000LL / p) break;
        dfs(i + 1, m * p, omega + 1);
    }
}
int main(int argc, char **argv) {
    N = atoll(argv[1]);
    int LIM = 100000000;
    if ((long long)LIM * LIM > N) {
        LIM = (int)sqrt((double)N) + 1;
        while ((long long)(LIM + 1) * (LIM + 1) <= N) LIM++;
        while ((long long)LIM * LIM > N) LIM--;
    }
    unsigned char *comp = calloc(LIM / 2 + 1, 1);
    for (int i = 3; 1LL * i * i <= LIM; i += 2) {
        if (!comp[i / 2]) {
            for (int j = i * i; j <= LIM; j += 2 * i) comp[j / 2] = 1;
        }
    }
    primes = malloc(sizeof(int) * 6000000);
    pi = 0;
    if (LIM >= 2) primes[pi++] = 2;
    for (int i = 3; i <= LIM; i += 2) if (!comp[i / 2]) primes[pi++] = i;
    free(comp);
    dfs(0, 1, 0);
    for (int k = 0; k < 16; k++) {
        __int128 ck = 0;
        for (int j = k; j < 16; j++) {
            if (!a[j]) continue;
            /* binomial(j, k) */
            long long binom = 1;
            for (int t = 1; t <= k; t++) binom = binom * (j - t + 1) / t;
            __int128 term = (__int128)binom * a[j];
            if ((j - k) & 1) ck -= term; else ck += term;
        }
        if (ck != 0) {
            long long v = (long long)ck;
            printf("%d %lld\n", k, v);
        }
    }
    return 0;
}
"""


def counts(n):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run(
            [exe, str(n)], capture_output=True, text=True, check=True
        )
    result = {}
    for line in out.stdout.splitlines():
        k, v = line.split()
        result[int(k)] = int(v)
    return result


def solve():
    mod = 1_000_000_007
    answer = 1
    for value in counts(10**16).values():
        answer = answer * (value % mod) % mod
    return answer


if __name__ == "__main__":
    print(solve())

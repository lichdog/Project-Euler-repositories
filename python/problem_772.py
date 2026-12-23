"""
Project Euler 772: Balancing the Partition
https://projecteuler.net/problem=772

Smallest N such that every partition of N into parts of size at most
10^8 can be split into two groups of equal sum, modulo 1,000,000,007.

Approach: the threshold is f(k) = 2 * lcm(1, ..., k).  For the lower
bound, if N < 2L with L = lcm(1, ..., k) and N even, some maximal
prime power a <= k does not divide N/2; partitioning N into parts of
size a plus one remainder part then admits no subfamily summing to
N/2, and odd N cannot be balanced at all.  For the upper bound,
every part divides L and the parts sum to 2L, and such a family of
divisors of L always has a subfamily summing to L (proved by
induction on the prime-power structure of L, grouping parts by the
exact power of each prime dividing them).  This gives f(3) = 12 and
f(30) mod 1,000,000,007 = 179092994 as in the statement.  The value
for k = 10^8 is 2 * prod_{p <= k} p^floor(log_p k), evaluated modulo
MOD by a sieve in an embedded C helper.

Answer: 83985379
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    const int K = 100000000;
    const long long MOD = 1000000007LL;
    unsigned char *composite = calloc(K + 1, 1);
    if (!composite) return 1;
    for (int i = 2; (long long)i * i <= K; i++) {
        if (!composite[i]) {
            for (long long j = 1LL * i * i; j <= K; j += i)
                composite[j] = 1;
        }
    }
    long long answer = 2;
    for (int p = 2; p <= K; p++) {
        if (composite[p]) continue;
        long long q = p;
        while (q <= K / p) q *= p;
        answer = answer * (q % MOD) % MOD;
    }
    printf("%lld\n", answer);
    free(composite);
    return 0;
}
"""


def solve() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(
            ["cc", "-O2", "-o", str(binary), str(source)],
            check=True,
        )
        output = subprocess.run(
            [str(binary)], check=True, capture_output=True, text=True
        ).stdout.strip()
    answer = int(output)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

"""Problem 614: Sum of special partition counts P(i) for i up to 10^7,
modulo 10^9+7, where special partitions have distinct parts and every even
part divisible by 4.
https://projecteuler.net/problem=614
Approach: The generating function is the product of (1+x^k) over k not
congruent to 2 mod 4, which simplifies to f2^2 f8/(f1 f4^2) in terms of
f_r = product (1-x^(rk)). Multiplying by f4^2/f8 = sum_k (-1)^k x^(4k^2)
gives f2^2/f1 = sum_k x^(k(k+1)/2), the triangular-number theta series.
Hence P(n) satisfies P(n) = t_n + 2*sum_{k>=1} (-1)^(k+1) P(n-4k^2),
where t_n is 1 for triangular n and 0 otherwise. The four residue classes
modulo 4 are independent and are evaluated in parallel by a compiled
helper.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#define MOD 1000000007LL
int main(int argc, char **argv){
    int n = atoi(argv[1]);
    /* a[r][m] holds P(4m + r); separate arrays per residue class */
    int *a[4];
    for(int r = 0; r < 4; r++)
        a[r] = calloc(n / 4 + 2, sizeof(int));
    char *tri = calloc(n + 1, 1);
    for(long long k = 0; k * (k + 1) / 2 <= n; k++)
        tri[k * (k + 1) / 2] = 1;
    a[0][0] = 1;
    #pragma omp parallel for schedule(static)
    for(int r = 0; r < 4; r++){
        for(int m = 0; 4LL * m + r <= n; m++){
            int i = 4 * m + r;
            if(i == 0) continue;
            long long sum = tri[i] ? 1 : 0;
            for(int k = 1; k * k <= m; k++){
                long long term = 2LL * a[r][m - k * k];
                if(k & 1) sum += term;
                else sum -= term;
            }
            sum %= MOD;
            if(sum < 0) sum += MOD;
            a[r][m] = (int)sum;
        }
    }
    long long total = 0;
    for(int r = 0; r < 4; r++){
        for(int m = 0; 4LL * m + r <= n; m++){
            if(4 * m + r == 0) continue;
            total += a[r][m];
            if(total >= (1LL << 60)) total %= MOD;
        }
    }
    printf("%lld\n", total % MOD);
    for(int i = 2; i < argc; i++){
        int q = atoi(argv[i]);
        printf("%d\n", a[q % 4][q / 4]);
    }
    return 0;
}
"""


def _run(n, queries=()):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "special.c")
        binary = os.path.join(tmp, "special")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        output = subprocess.check_output(
            [binary, str(n)] + [str(q) for q in queries], text=True
        )
    return [int(line) for line in output.split()]


def special_partition_sum(n):
    return _run(n)[0]


def solve():
    return special_partition_sum(10**7)


if __name__ == "__main__":
    print(solve())

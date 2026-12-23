"""Problem 507: Sum of shortest lattice vector lengths for 20 million tribonacci vector pairs.
https://projecteuler.net/problem=507
Approach: Each pair of vectors generates a two-dimensional lattice; Gauss
reduction gives a reduced basis, after which the shortest vector in the
Manhattan norm is among the combinations with coefficients in [-2, 2]
(for a reduced basis, a shortest vector kV+lW satisfies
k^2-|kl|+l^2<=3).  The tribonacci residues are generated sequentially and
the reduction is done in a small compiled helper.
"""
import os
import re
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
typedef long long i64;
typedef __int128 i128;
static const i64 MOD = 10000000LL;

static i128 norm2(i64 v[3]) {
    return (i128)v[0] * v[0] + (i128)v[1] * v[1] + (i128)v[2] * v[2];
}

static i64 shortest_length(i64 v[3], i64 w[3]) {
    for (;;) {
        if (norm2(w) < norm2(v)) {
            for (int i = 0; i < 3; i++) {
                i64 tmp = v[i]; v[i] = w[i]; w[i] = tmp;
            }
        }
        i128 dot = (i128)v[0] * w[0] + (i128)v[1] * w[1] + (i128)v[2] * w[2];
        i128 norm_v = norm2(v);
        i64 m;
        if (dot >= 0) m = (i64)((2 * dot + norm_v) / (2 * norm_v));
        else m = -(i64)((-2 * dot + norm_v) / (2 * norm_v));
        if (m == 0) break;
        for (int i = 0; i < 3; i++) w[i] -= m * v[i];
    }
    i128 best = -1;
    for (int k = -2; k <= 2; k++) {
        for (int ell = -2; ell <= 2; ell++) {
            if (k == 0 && ell == 0) continue;
            if (abs(k) == 2 && abs(ell) == 2) continue;
            i128 length = 0;
            for (int i = 0; i < 3; i++) {
                i128 x = (i128)k * v[i] + (i128)ell * w[i];
                length += x >= 0 ? x : -x;
            }
            if (best < 0 || length < best) best = length;
        }
    }
    return (i64)best;
}

typedef struct { i64 m[3][3]; } Matrix;

static Matrix mat_mul(Matrix a, Matrix b) {
    Matrix c;
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++) {
            i128 sum = 0;
            for (int k = 0; k < 3; k++) sum += (i128)a.m[i][k] * b.m[k][j];
            c.m[i][j] = (i64)(sum % MOD);
        }
    return c;
}

static void start_state(long long start, i64 state[3]) {
    /* Advance [r_1, r_2, r_3] by 12*start steps. */
    Matrix result = {{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}};
    Matrix base = {{{0, 1, 0}, {0, 0, 1}, {1, 1, 1}}};
    long long exponent = 12 * start;
    while (exponent) {
        if (exponent & 1) result = mat_mul(base, result);
        base = mat_mul(base, base);
        exponent >>= 1;
    }
    i64 initial[3] = {0, 1, 1};
    for (int i = 0; i < 3; i++) {
        i128 sum = 0;
        for (int k = 0; k < 3; k++) sum += (i128)result.m[i][k] * initial[k];
        state[i] = (i64)(sum % MOD);
    }
}

int main(int argc, char **argv) {
    long long count = atoll(argv[1]);
    int threads = omp_get_max_threads();
    i128 *partials = calloc(threads, sizeof(i128));
    #pragma omp parallel
    {
        int tid = omp_get_thread_num();
        long long start = count * tid / threads;
        long long end = count * (tid + 1) / threads;
        i64 state[3];
        start_state(start, state);
        i64 x = state[0], y = state[1], z = state[2];
        i128 total = 0;
        for (long long n = start; n < end; n++) {
            i64 r[12];
            for (int i = 0; i < 12; i++) {
                r[i] = x;
                i64 next = (x + y + z) % MOD;
                x = y; y = z; z = next;
            }
            i64 v[3] = {r[0] - r[1], r[2] + r[3], r[4] * r[5]};
            i64 w[3] = {r[6] - r[7], r[8] + r[9], r[10] * r[11]};
            total += shortest_length(v, w);
        }
        partials[tid] = total;
    }
    i128 total = 0;
    for (int i = 0; i < threads; i++) total += partials[i];
    char buf[64];
    int pos = 63;
    buf[pos] = '\0';
    if (total == 0) buf[--pos] = '0';
    while (total > 0) {
        buf[--pos] = '0' + (int)(total % 10);
        total /= 10;
    }
    printf("total=%s\n", buf + pos);
    return 0;
}
"""


def solve(count=20_000_000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "lattice.c")
        binary = os.path.join(tmp, "lattice")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output([binary, str(count)], text=True, env=env)
    return int(re.search(r"total=(\d+)", output).group(1))


if __name__ == "__main__":
    print(solve())

"""Problem 979: Number of 20-step walks on the heptagonal tiling returning to the starting tile.
Approach: Tile centres are generated in the Poincare disc by breadth-first search: neighbours of a centre z with orientation theta are the Moebius images of rho * exp(i(theta + 2 pi k/7)), where rho = tanh(apothem) and the apothem satisfies cosh(apothem) = cos(pi/3)/sin(pi/7). Centres are identified with a spatial hash table. Only tiles within graph distance 10 can occur on a 20-step return walk, so the patch of radius 10 (76616 tiles) is built and walk counts are propagated for 20 steps in an embedded C helper.
Answer: 189306828278449
Link: https://projecteuler.net/problem=979
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

static double rho;

typedef struct {
    double complex z;
    double theta;
    int dist;
    int adj[7];
    int deg;
} Node;

static Node *nodes;
static int nn = 0, cap = 0;

#define HSIZE (1 << 19)
static int *htable;
static int *hnext;
static const double CELL = 0.00002;

static unsigned hashkey(long long ix, long long iy) {
    unsigned long long h = ((unsigned long long)(ix + 100000) << 32)
                           | (unsigned int)(iy + 100000);
    h ^= h >> 33;
    h *= 0xff51afd7ed558ccdULL;
    h ^= h >> 33;
    return (unsigned)h & (HSIZE - 1);
}

static int find_node(double complex z) {
    long long ix = floor(creal(z) / CELL), iy = floor(cimag(z) / CELL);
    for (long long dx = -1; dx <= 1; dx++)
        for (long long dy = -1; dy <= 1; dy++) {
            unsigned h = hashkey(ix + dx, iy + dy);
            for (int idx = htable[h]; idx; idx = hnext[idx - 1]) {
                int i = idx - 1;
                if (cabs(nodes[i].z - z) < 1e-7) return i;
            }
        }
    return -1;
}

static int add_node(double complex z, double theta, int dist) {
    if (nn >= cap) {
        cap = cap ? cap * 2 : 1024;
        nodes = realloc(nodes, cap * sizeof(Node));
        hnext = realloc(hnext, cap * sizeof(int));
    }
    int i = nn++;
    nodes[i].z = z;
    nodes[i].theta = theta;
    nodes[i].dist = dist;
    nodes[i].deg = 0;
    long long ix = floor(creal(z) / CELL), iy = floor(cimag(z) / CELL);
    unsigned h = hashkey(ix, iy);
    hnext[i] = htable[h];
    htable[h] = i + 1;
    return i;
}

static void neighbours(Node *nd, double complex *out, double *thetas) {
    for (int k = 0; k < 7; k++) {
        double complex w = rho * cexp(I * (nd->theta + 2 * M_PI * k / 7));
        double complex zp = (nd->z + w) / (1 + conj(nd->z) * w);
        double complex back = (nd->z - zp) / (1 - conj(zp) * nd->z);
        out[k] = zp;
        thetas[k] = carg(back);
    }
}

static void add_edge(int i, int j) {
    for (int t = 0; t < nodes[i].deg; t++)
        if (nodes[i].adj[t] == j) return;
    nodes[i].adj[nodes[i].deg++] = j;
}

int main(int argc, char **argv) {
    int steps = atoi(argv[1]);
    int radius = steps / 2;
    double apothem = acosh(cos(M_PI / 3) / sin(M_PI / 7));
    rho = tanh(apothem);
    htable = calloc(HSIZE, sizeof(int));
    add_node(0, 0, 0);
    for (int i = 0; i < nn; i++) {
        if (nodes[i].dist >= radius) continue;
        double complex out[7];
        double th[7];
        neighbours(&nodes[i], out, th);
        for (int k = 0; k < 7; k++) {
            int j = find_node(out[k]);
            if (j < 0) j = add_node(out[k], th[k], nodes[i].dist + 1);
            add_edge(i, j);
        }
    }
    /* Boundary tiles: record edges to tiles inside the patch. */
    for (int i = 0; i < nn; i++) {
        if (nodes[i].dist != radius) continue;
        double complex out[7];
        double th[7];
        neighbours(&nodes[i], out, th);
        for (int k = 0; k < 7; k++) {
            int j = find_node(out[k]);
            if (j >= 0) add_edge(i, j);
        }
    }
    long long *dp = calloc(nn, sizeof(long long));
    long long *ndp = calloc(nn, sizeof(long long));
    dp[0] = 1;
    for (int step = 0; step < steps; step++) {
        memset(ndp, 0, nn * sizeof(long long));
        for (int i = 0; i < nn; i++)
            if (dp[i])
                for (int t = 0; t < nodes[i].deg; t++)
                    ndp[nodes[i].adj[t]] += dp[i];
        long long *tmp = dp;
        dp = ndp;
        ndp = tmp;
    }
    printf("%lld\n", dp[0]);
    return 0;
}
"""


def return_walks(steps):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(
            ["cc", "-O2", "-std=c11", src, "-o", exe, "-lm"], check=True
        )
        out = subprocess.run(
            [exe, str(steps)], check=True, capture_output=True, text=True
        )
    return int(out.stdout.strip())


def solve():
    assert return_walks(4) == 119
    return return_walks(20)


if __name__ == "__main__":
    print(solve())

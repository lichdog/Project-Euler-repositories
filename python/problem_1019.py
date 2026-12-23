"""Problem 1019: Number of skeletons of the regular dodecahedron up to rotation.
Approach: Burnside's lemma over the 60 rotations.  The rotation group is
generated from coordinate rotations about a face axis and a vertex axis.
For a non-identity rotation, invariant edge sets are unions of its edge
orbits and are enumerated directly.  For the identity, connected edge sets
are counted by a subset DP over the 20 vertices: with A[S]=2^(edges inside
S) and C[S] the connected spanning edge sets on S, removing the component
of the least vertex gives A[S] = sum_T C[T] A[S-T] over connected T, which
is evaluated in embedded C by increasing |S|.  The same code applied to the
tetrahedron gives the stated 10.
Answer: 2423212
Link: https://projecteuler.net/problem=1019
"""
import itertools
import math
import pathlib
import subprocess
import tempfile
from collections import Counter

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int n, m;
static int edges[64][2];
static long long identity_count(void) {
    int adj[32] = {0};
    for (int i = 0; i < m; i++) {
        adj[edges[i][0]] |= 1 << edges[i][1];
        adj[edges[i][1]] |= 1 << edges[i][0];
    }
    int N = 1 << n;
    int *ecnt = malloc(N * sizeof(int));
    long long *A = malloc(N * sizeof(long long));
    long long *C = malloc(N * sizeof(long long));
    ecnt[0] = 0;
    for (int S = 1; S < N; S++) {
        int v = __builtin_ctz(S);
        int T = S ^ (1 << v);
        ecnt[S] = ecnt[T] + __builtin_popcount(adj[v] & T);
    }
    for (int S = 0; S < N; S++) {
        A[S] = 1LL << ecnt[S];
        C[S] = A[S];
    }
    int *conn = malloc(N * sizeof(int));
    int nconn = 0;
    for (int S = 1; S < N; S++) {
        int v = __builtin_ctz(S);
        int reach = 1 << v, frontier = reach;
        while (frontier) {
            int nxt = 0, f = frontier;
            while (f) {
                int u = __builtin_ctz(f);
                f &= f - 1;
                nxt |= adj[u];
            }
            nxt &= S & ~reach;
            reach |= nxt;
            frontier = nxt;
        }
        if (reach == S) conn[nconn++] = S;
    }
    for (int sz = 1; sz <= n; sz++) {
        for (int i = 0; i < nconn; i++) {
            int T = conn[i];
            if (__builtin_popcount(T) != sz) continue;
            long long cT = sz == 1 ? 1 : C[T];
            if (!cT) continue;
            int v = __builtin_ctz(T);
            int rest = ((N - 1) ^ T) & ~((1 << v) - 1);
            for (int sub = rest; sub; sub = (sub - 1) & rest) {
                C[T | sub] -= cT * A[sub];
            }
        }
    }
    long long total = 0;
    for (int S = 0; S < N; S++)
        if (__builtin_popcount(S) >= 2) total += C[S];
    free(ecnt); free(A); free(C); free(conn);
    return total;
}
static long long fixed_count(int *eperm) {
    int seen[64] = {0};
    uint32_t orbit_mask[64];
    int norb = 0;
    for (int i = 0; i < m; i++) {
        if (seen[i]) continue;
        uint32_t mask = 0;
        int j = i;
        while (!seen[j]) {
            seen[j] = 1;
            mask |= 1u << j;
            j = eperm[j];
        }
        orbit_mask[norb++] = mask;
    }
    long long total = 0;
    int subsets = 1 << norb;
    uint32_t *union_mask = malloc(subsets * sizeof(uint32_t));
    union_mask[0] = 0;
    for (int s = 1; s < subsets; s++) {
        int b = __builtin_ctz(s);
        union_mask[s] = union_mask[s ^ (1 << b)] | orbit_mask[b];
    }
    for (int s = 1; s < subsets; s++) {
        uint32_t em = union_mask[s];
        int adjv[32] = {0};
        int support = 0;
        uint32_t bits = em;
        while (bits) {
            int e = __builtin_ctz(bits);
            bits &= bits - 1;
            int a = edges[e][0], b = edges[e][1];
            adjv[a] |= 1 << b;
            adjv[b] |= 1 << a;
            support |= (1 << a) | (1 << b);
        }
        int start = __builtin_ctz(support);
        int reach = 1 << start, frontier = reach;
        while (frontier) {
            int nxt = 0, f = frontier;
            while (f) {
                int u = __builtin_ctz(f);
                f &= f - 1;
                nxt |= adjv[u];
            }
            nxt &= support & ~reach;
            reach |= nxt;
            frontier = nxt;
        }
        if (reach == support) total++;
    }
    free(union_mask);
    return total;
}
int main(void) {
    if (scanf("%d %d", &n, &m) != 2) return 1;
    for (int i = 0; i < m; i++)
        if (scanf("%d %d", &edges[i][0], &edges[i][1]) != 2) return 1;
    int g;
    if (scanf("%d", &g) != 1) return 1;
    long long sum = identity_count();
    for (int i = 0; i < g; i++) {
        int eperm[64];
        for (int j = 0; j < m; j++)
            if (scanf("%d", &eperm[j]) != 1) return 1;
        sum += fixed_count(eperm);
    }
    long long group_order = g + 1;
    if (sum % group_order != 0) return 2;
    printf("%lld\n", sum / group_order);
    return 0;
}
"""


def rotation(axis, degrees):
    x, y, z = axis
    norm = math.sqrt(x * x + y * y + z * z)
    x, y, z = x / norm, y / norm, z / norm
    th = math.radians(degrees)
    c, s, C = math.cos(th), math.sin(th), 1 - math.cos(th)
    return [
        [c + x * x * C, x * y * C - z * s, x * z * C + y * s],
        [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
        [z * x * C - y * s, z * y * C + x * s, c + z * z * C],
    ]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def skeleton_count(vertices, generators):
    n = len(vertices)

    def dist2(u, v):
        return sum((a - b) ** 2 for a, b in zip(u, v))

    dmin = min(dist2(vertices[i], vertices[j])
               for i in range(n) for j in range(i + 1, n))
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)
             if abs(dist2(vertices[i], vertices[j]) - dmin) < 1e-6]

    def perm_of(mat):
        perm = []
        for v in vertices:
            w = tuple(sum(mat[i][k] * v[k] for k in range(3)) for i in range(3))
            j = min(range(n), key=lambda jj: dist2(w, vertices[jj]))
            assert dist2(w, vertices[j]) < 1e-6
            perm.append(j)
        return tuple(perm)

    identity = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    group = {perm_of(identity): identity}
    frontier = [identity]
    while frontier:
        mat = frontier.pop()
        for gen in generators:
            new = matmul(gen, mat)
            p = perm_of(new)
            if p not in group:
                group[p] = new
                frontier.append(new)

    edge_index = {e: i for i, e in enumerate(edges)}
    nonidentity = []
    for perm in group:
        if perm == tuple(range(n)):
            continue
        eperm = []
        for i, j in edges:
            a, b = sorted((perm[i], perm[j]))
            eperm.append(edge_index[(a, b)])
        nonidentity.append(eperm)

    inp = f"{n} {len(edges)}\n"
    inp += "\n".join(f"{a} {b}" for a, b in edges) + "\n"
    inp += f"{len(nonidentity)}\n"
    inp += "\n".join(" ".join(map(str, e)) for e in nonidentity) + "\n"
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "sol.c"
        exe = pathlib.Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe)], input=inp.encode())
    return int(out), len(group), len(edges)


def solve():
    phi = (1 + math.sqrt(5)) / 2
    vertices = [tuple(float(x) for x in s)
                for s in itertools.product([-1, 1], repeat=3)]
    for a, b in itertools.product([-1, 1], repeat=2):
        vertices.append((0, a * phi, b / phi))
        vertices.append((a / phi, 0, b * phi))
        vertices.append((a * phi, b / phi, 0))
    count, group_order, nedges = skeleton_count(
        vertices, [rotation((0, 1, phi), 72), rotation((1, 1, 1), 120)]
    )
    assert (group_order, nedges) == (60, 30)
    return count


if __name__ == "__main__":
    tetra = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    tetra_count, tetra_group, _ = skeleton_count(
        tetra, [rotation((1, 1, 1), 120), rotation((1, 0, 0), 180)]
    )
    assert (tetra_count, tetra_group) == (10, 12)
    print(solve())

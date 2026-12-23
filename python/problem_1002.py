"""Problem 1002: Maximise above connections in a bipartite-connectable array of 80000 pairs.
Approach: Two chords drawn on the same side intersect exactly when the chords
cross, so a valid drawing is a proper 2-colouring of the crossing graph.
Each connected component can be flipped independently, so the optimum puts
the larger colour class of every component above.  Crossing pairs are found
by sweeping left endpoints while keeping the active chords; this is done in
embedded C, followed by breadth-first colouring.  The example
[0,1,2,1,0,2] gives 2.
Answer: 55047
Link: https://projecteuler.net/problem=1002
"""
import pathlib
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int l, r, id; } Chord;
static int cmp_chord(const void *a, const void *b) {
    int x = ((const Chord *)a)->l, y = ((const Chord *)b)->l;
    return (x > y) - (x < y);
}
int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 1;
    Chord *ch = malloc(n * sizeof(Chord));
    for (int i = 0; i < n; i++) {
        if (scanf("%d %d", &ch[i].l, &ch[i].r) != 2) return 1;
        ch[i].id = i;
    }
    qsort(ch, n, sizeof(Chord), cmp_chord);
    /* Adjacency in a growable edge list (each crossing stored twice). */
    size_t ecap = 1 << 20, en = 0;
    int *edges = malloc(ecap * 2 * sizeof(int));
    int *active_r = malloc(n * sizeof(int));
    int *active_id = malloc(n * sizeof(int));
    int na = 0;
    for (int i = 0; i < n; i++) {
        int l = ch[i].l, r = ch[i].r, id = ch[i].id;
        int w = 0;
        for (int j = 0; j < na; j++) {
            if (active_r[j] > l) {
                if (active_r[j] < r) {
                    if (en + 2 > ecap) {
                        ecap *= 2;
                        edges = realloc(edges, ecap * 2 * sizeof(int));
                    }
                    edges[2 * en] = id; edges[2 * en + 1] = active_id[j]; en++;
                    edges[2 * en] = active_id[j]; edges[2 * en + 1] = id; en++;
                }
                active_r[w] = active_r[j];
                active_id[w] = active_id[j];
                w++;
            }
        }
        na = w;
        active_r[na] = r;
        active_id[na] = id;
        na++;
    }
    /* CSR adjacency. */
    int *deg = calloc(n, sizeof(int));
    for (size_t e = 0; e < en; e++) deg[edges[2 * e]]++;
    int *start = malloc((n + 1) * sizeof(int));
    start[0] = 0;
    for (int i = 0; i < n; i++) start[i + 1] = start[i] + deg[i];
    int *adj = malloc((en ? en : 1) * sizeof(int));
    int *fill = malloc(n * sizeof(int));
    memcpy(fill, start, n * sizeof(int));
    for (size_t e = 0; e < en; e++) adj[fill[edges[2 * e]]++] = edges[2 * e + 1];
    signed char *color = malloc(n);
    memset(color, -1, n);
    int *queue = malloc(n * sizeof(int));
    long long total = 0;
    for (int s = 0; s < n; s++) {
        if (color[s] >= 0) continue;
        color[s] = 0;
        int qh = 0, qt = 0;
        queue[qt++] = s;
        long long cnt[2] = {0, 0};
        while (qh < qt) {
            int u = queue[qh++];
            cnt[color[u]]++;
            for (int e = start[u]; e < start[u + 1]; e++) {
                int v = adj[e];
                if (color[v] < 0) {
                    color[v] = color[u] ^ 1;
                    queue[qt++] = v;
                } else if (color[v] == color[u]) {
                    return 2; /* not bipartite */
                }
            }
        }
        total += cnt[0] > cnt[1] ? cnt[0] : cnt[1];
    }
    printf("%lld\n", total);
    return 0;
}
"""


def max_above(array):
    pos = {}
    for i, v in enumerate(array):
        pos.setdefault(v, []).append(i)
    chords = list(pos.values())
    inp = f"{len(chords)}\n" + "\n".join(f"{l} {r}" for l, r in chords) + "\n"
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "sol.c"
        exe = pathlib.Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe)], input=inp.encode())
    return int(out)


def solve():
    data = pathlib.Path(__file__).with_name("data") / "1002_input.txt"
    array = list(map(int, data.read_text().strip().split(",")))
    return max_above(array)


if __name__ == "__main__":
    assert max_above([0, 1, 2, 1, 0, 2]) == 2
    print(solve())

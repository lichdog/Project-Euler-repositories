"""Magic bracelets: cycles in a graph defined by x^2 + 1 products.

https://projecteuler.net/problem=846

Allowed bead values are 1, 2, p^k and 2p^k for odd primes p; join a-b when
ab - 1 is a perfect square.  Magic bracelets are exactly the simple cycles
of length at least 3 in this graph, and potency is the sum of vertex
labels.  Edges are generated efficiently: for a = p^k or 2p^k with
p = 1 (mod 4) (other odd primes admit no edge), roots of x^2 = -1 (mod a)
are found by Hensel lifting and x runs over the corresponding residue
classes with b = (x^2+1)/a.  Every cycle lies in a single biconnected
component of the 2-core, so components are extracted (lowlink DFS) and
cycles enumerated component by component in a C helper, canonically:
start at the smallest vertex of the cycle and fix the orientation by
requiring the second vertex to be smaller than the last.

Answer: 9851175623
"""
import math
import subprocess
import sys
import tempfile
import os
from collections import defaultdict, deque

sys.setrecursionlimit(1000000)

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int nv;
static uint64_t adj[64];
static long long values[64];
static long long total;
static int start;
static void dfs(int u, uint64_t visited, int len, long long path_sum,
                int second) {
    if (len >= 3 && (adj[u] >> start & 1ULL) && second < u)
        total += path_sum;
    uint64_t cand = adj[u] & ~visited;
    cand &= (~0ULL << (start + 1));
    while (cand) {
        int v = __builtin_ctzll(cand);
        cand &= cand - 1;
        dfs(v, visited | (1ULL << v), len + 1, path_sum + values[v],
            len == 1 ? v : second);
    }
}
int main(void) {
    int nblocks;
    if (scanf("%d", &nblocks) != 1) return 1;
    total = 0;
    for (int b = 0; b < nblocks; b++) {
        int ne;
        scanf("%d %d", &nv, &ne);
        for (int i = 0; i < nv; i++) { scanf("%lld", &values[i]); adj[i] = 0; }
        for (int i = 0; i < ne; i++) {
            int u, v; scanf("%d %d", &u, &v);
            adj[u] |= 1ULL << v;
            adj[v] |= 1ULL << u;
        }
        for (start = 0; start < nv; start++)
            dfs(start, 1ULL << start, 1, values[start], -1);
    }
    printf("%lld\n", total);
    return 0;
}
"""


def build_graph(n):
    is_prime = bytearray(b"\x01") * (n + 1)
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i:n + 1:i] = b"\x00" * len(is_prime[i * i:n + 1:i])
    allowed = bytearray(n + 1)
    allowed[1] = 1
    if n >= 2:
        allowed[2] = 1
    info = {}
    for p in range(3, n + 1):
        if not is_prime[p]:
            continue
        q, k = p, 1
        while q <= n:
            allowed[q] = 1
            info[q] = (p, k, 1)
            if 2 * q <= n:
                allowed[2 * q] = 1
                info[2 * q] = (p, k, 2)
            if q > n // p:
                break
            q *= p
            k += 1
    adj = defaultdict(list)

    def add_edge(a, b):
        if a < b <= n and allowed[b]:
            adj[a].append(b)
            adj[b].append(a)

    x = 1
    while x * x + 1 <= n:
        add_edge(1, x * x + 1)
        x += 1
    x = 1
    while (x * x + 1) // 2 <= n:
        add_edge(2, (x * x + 1) // 2)
        x += 2
    root_cache = {}

    def sqrt_minus1_prime(p):
        if p not in root_cache:
            for g in range(2, 100):
                r = pow(g, (p - 1) // 4, p)
                if r * r % p == p - 1:
                    root_cache[p] = r
                    break
        return root_cache[p]

    def lift(r, p, k):
        mod = p
        for _ in range(1, k):
            mod2 = mod * p
            r = (r - (r * r + 1) * pow(2 * r, -1, mod2)) % mod2
            mod = mod2
        return r

    for a in range(3, n + 1):
        if not allowed[a]:
            continue
        p, k, twice = info[a]
        if p % 4 != 1:
            continue
        r = lift(sqrt_minus1_prime(p), p, k)
        mod = p ** k
        roots = []
        for rr in (r, mod - r):
            if twice == 1:
                roots.append(rr)
            else:
                roots.append(rr if rr % 2 == 1 else rr + mod)
        x_max = math.isqrt(a * n - 1)
        for rr in roots:
            x = rr if rr else rr + a
            while x <= x_max:
                b = (x * x + 1) // a
                if b > a:
                    add_edge(a, b)
                x += a
    return adj


def biconnected_blocks(adj, n):
    deg = {v: len(adj[v]) for v in range(1, n + 1)}
    queue = deque([v for v in deg if deg[v] < 2])
    removed = set()
    while queue:
        v = queue.popleft()
        if v in removed:
            continue
        removed.add(v)
        for y in adj[v]:
            if y not in removed:
                deg[y] -= 1
                if deg[y] < 2:
                    queue.append(y)
    core = [v for v in range(1, n + 1) if v not in removed]
    core_set = set(core)
    disc, low, stack, blocks = {}, {}, [], []
    timer = [0]

    def dfs(v, parent):
        disc[v] = low[v] = timer[0]
        timer[0] += 1
        for y in adj[v]:
            if y not in core_set:
                continue
            if y not in disc:
                stack.append((v, y))
                dfs(y, v)
                low[v] = min(low[v], low[y])
                if low[y] >= disc[v]:
                    block = []
                    while True:
                        e = stack.pop()
                        block.append(e)
                        if e == (v, y):
                            break
                    blocks.append(block)
            elif y != parent and disc[y] < disc[v]:
                stack.append((v, y))
                low[v] = min(low[v], disc[y])

    for v in core:
        if v not in disc:
            dfs(v, None)
    return [b for b in blocks if len(b) >= 3]


def f_value(n, exe):
    adj = build_graph(n)
    blocks = biconnected_blocks(adj, n)
    lines = [str(len(blocks))]
    for block in blocks:
        verts = sorted({x for e in block for x in e})
        index = {v: i for i, v in enumerate(verts)}
        lines.append(f"{len(verts)} {len(block)}")
        lines.append(" ".join(map(str, verts)))
        for a, b in block:
            lines.append(f"{index[a]} {index[b]}")
    out = subprocess.run([exe], input="\n".join(lines), capture_output=True,
                         text=True, check=True)
    return int(out.stdout.strip())


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        assert f_value(20, exe) == 258
        assert f_value(100, exe) == 538768
        ans = f_value(10 ** 6, exe)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Count Boolean functions avoiding simultaneous truth on a shift-register orbit.

https://projecteuler.net/problem=703

The condition T(x) AND T(f(x)) = false for all x says the set of x
with T(x) true is an independent set in the functional graph of f on
2^n vertices.  Each component of a functional graph is a directed
cycle with rooted trees feeding in.  Eliminating tree vertices in
topological order, dp0[v] and dp1[v] count independent sets of the
eliminated part given v unselected or selected: when a leaf u feeding
into v is removed, dp0[v] gains a factor dp0[u] + dp1[u] and dp1[v]
gains a factor dp0[u].  The remaining cycles are then counted by a
two-case linear DP around each cycle (a self-loop forces its vertex
unselected), and component counts multiply.

Answer: 843437991
"""

from collections import deque

MOD = 1_001_001_011


def S(n):
    size = 1 << n
    mask = size - 1
    f = [0] * size
    indegree = [0] * size
    for x in range(size):
        b1 = (x >> (n - 1)) & 1
        b2 = (x >> (n - 2)) & 1
        b3 = (x >> (n - 3)) & 1
        y = ((x << 1) & mask) | (b1 & (b2 ^ b3))
        f[x] = y
        indegree[y] += 1

    dp0 = [1] * size
    dp1 = [1] * size
    queue = deque(x for x in range(size) if indegree[x] == 0)
    removed = [False] * size
    while queue:
        u = queue.popleft()
        removed[u] = True
        v = f[u]
        dp0[v] = dp0[v] * (dp0[u] + dp1[u]) % MOD
        dp1[v] = dp1[v] * dp0[u] % MOD
        indegree[v] -= 1
        if indegree[v] == 0:
            queue.append(v)

    answer = 1
    seen = [False] * size
    for start in range(size):
        if removed[start] or seen[start]:
            continue
        # Collect the cycle containing start.
        cycle = []
        x = start
        while not seen[x]:
            seen[x] = True
            cycle.append(x)
            x = f[x]
        if len(cycle) == 1:
            answer = answer * dp0[cycle[0]] % MOD
            continue
        # Independent sets on a cycle with vertex weights dp0/dp1.
        # Case 1: first vertex unselected.
        prev0, prev1 = dp0[cycle[0]], 0
        for v in cycle[1:]:
            prev0, prev1 = (prev0 + prev1) * dp0[v] % MOD, prev0 * dp1[v] % MOD
        total = (prev0 + prev1) % MOD
        # Case 2: first vertex selected (so last must be unselected).
        prev0, prev1 = 0, dp1[cycle[0]]
        for v in cycle[1:]:
            prev0, prev1 = (prev0 + prev1) * dp0[v] % MOD, prev0 * dp1[v] % MOD
        total = (total + prev0) % MOD
        answer = answer * total % MOD
    return answer


def solve():
    assert S(3) == 35
    assert S(4) == 2118
    return S(20)


if __name__ == "__main__":
    print(solve())

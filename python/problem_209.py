"""Problem 209: Count 6-input binary truth tables tau with tau(a,b,c,d,e,f) AND tau(b,c,d,e,f,a XOR (b AND c)) = 0 for all inputs.
Approach: The condition forbids ones at both ends of each edge of the functional graph on 64 inputs induced by the shift map, so the count is the number of independent sets, computed component by component: tree DP on the branches feeding each cycle, then a two-case DP around the cycle.
Answer: 15964587728784
"""
import sys
sys.setrecursionlimit(10000)

def solve():
    nxt = []
    for s in range(64):
        a, b, c, d, e, f = [(s >> i) & 1 for i in (5, 4, 3, 2, 1, 0)]
        t = 0
        for bit in (b, c, d, e, f, a ^ (b & c)):
            t = (t << 1) | bit
        nxt.append(t)
    rev = [[] for _ in range(64)]
    for s, t in enumerate(nxt):
        rev[t].append(s)

    def tree_dp(root, parent):
        # (ways with root 0, ways with root 1) for the reverse tree at root.
        dp0 = dp1 = 1
        for child in rev[root]:
            if child == parent:
                continue
            c0, c1 = tree_dp(child, root)
            dp0 *= c0 + c1
            dp1 *= c0
        return dp0, dp1

    visited = [False] * 64
    total = 1
    for s in range(64):
        if visited[s]:
            continue
        path = []
        cur = s
        while not visited[cur] and cur not in path:
            path.append(cur)
            cur = nxt[cur]
        for node in path:
            visited[node] = True
        if cur not in path:
            continue
        cycle = path[path.index(cur):]
        pairs = [tree_dp(node, cycle[i - 1]) for i, node in enumerate(cycle)]
        if len(cycle) == 1:
            total *= pairs[0][0] if nxt[cycle[0]] == cycle[0] else pairs[0][0] + pairs[0][1]
            continue
        component = 0
        for first in (0, 1):
            dp = {first: pairs[0][first]}
            for i in range(1, len(pairs)):
                nd = {}
                for prev, value in dp.items():
                    nd[0] = nd.get(0, 0) + value * pairs[i][0]
                    if prev == 0:
                        nd[1] = nd.get(1, 0) + value * pairs[i][1]
                dp = nd
            component += sum(dp.values()) if first == 0 else dp.get(0, 0)
        total *= component
    return total
if __name__ == "__main__":
    print(solve())

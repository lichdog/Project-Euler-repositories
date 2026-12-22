"""Problem 289: Count non-crossing Eulerian cycles in a 6 by 10 array of circles, modulo 10^10.
Approach: At each lattice point the incident arcs must be paired non-crossingly; a plug dynamic program sweeps the points row by row, tracking how frontier arcs are connected and forbidding premature closed cycles.
Answer: 6567944538
"""
import math
from collections import defaultdict

def _count(m, n, mod):
    def vid(x, y):
        return y * (m + 1) + x
    edges = []
    for y in range(n):
        for x in range(m):
            corners = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
            for i in range(4):
                u, v = corners[i], corners[(i + 1) % 4]
                edges.append((vid(*u), vid(*v), (x + 0.5, y + 0.5), u, v))
    vertices = (m + 1) * (n + 1)
    incident = [[] for _ in range(vertices)]
    for eid, (u, v, *_rest) in enumerate(edges):
        incident[u].append(eid)
        incident[v].append(eid)
    # Cyclic order of arcs at each vertex, from a point just along each arc.
    order = []
    for v in range(vertices):
        vx, vy = v % (m + 1), v // (m + 1)
        lst = []
        for eid in incident[v]:
            _u, _w, centre, uc, wc = edges[eid]
            other = wc if uc == (vx, vy) else uc
            a0 = math.atan2(vy - centre[1], vx - centre[0])
            a1 = math.atan2(other[1] - centre[1], other[0] - centre[0])
            da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
            eps = 0.01 if da > 0 else -0.01
            px = centre[0] + math.sqrt(0.5) * math.cos(a0 + eps)
            py = centre[1] + math.sqrt(0.5) * math.sin(a0 + eps)
            lst.append((math.atan2(py - vy, px - vx), eid))
        lst.sort()
        order.append([eid for _ang, eid in lst])

    def matchings(items):
        if not items:
            return [[]]
        res = []
        for j in range(1, len(items), 2):
            for inside in matchings(items[1:j]):
                for outside in matchings(items[j + 1:]):
                    res.append([(items[0], items[j])] + inside + outside)
        return res

    def frontier(processed):
        fr = []
        for eid, (u, v, *_rest) in enumerate(edges):
            if (u in processed) ^ (v in processed):
                unproc = v if u in processed else u
                proc = u if u in processed else v
                fr.append((unproc, proc, eid))
        fr.sort()
        return [eid for _a, _b, eid in fr]

    dp = {(): 1}
    processed = set()
    cur_frontier = []
    transition_cache = {}
    for vi in range(vertices):
        inc = order[vi]
        incoming = [eid for eid in inc if eid in cur_frontier]
        outgoing = [eid for eid in inc if eid not in cur_frontier]
        new_processed = processed | {vi}
        new_frontier = frontier(new_processed)
        pos = {eid: i for i, eid in enumerate(cur_frontier)}
        out_pos = {eid: i for i, eid in enumerate(outgoing)}
        f_size = len(cur_frontier)
        # Tokens: 0..f_size-1 are frontier component labels (by position),
        # then one token per outgoing edge.
        def token(eid):
            return pos[eid] if eid in pos else f_size + out_pos[eid]
        matching_tokens = tuple(
            tuple((token(a), token(b)) for a, b in matching)
            for matching in matchings(inc)
        )
        new_tokens = tuple(token(eid) for eid in new_frontier)
        signature = (f_size, len(outgoing), matching_tokens, new_tokens,
                     vi == vertices - 1)
        ndp = defaultdict(int)
        for state, count in dp.items():
            key = (signature, state)
            outcomes = transition_cache.get(key)
            if outcomes is None:
                outcomes = []
                n_tokens = f_size + len(outgoing)
                for matching in matching_tokens:
                    parent = list(range(n_tokens))
                    # Frontier positions sharing a label start connected.
                    first = {}
                    for i, label in enumerate(state):
                        if label in first:
                            parent[i] = first[label]
                        else:
                            first[label] = i
                    def find(a):
                        while parent[a] != a:
                            parent[a] = parent[parent[a]]
                            a = parent[a]
                        return a
                    for a, b in matching:
                        ra, rb = find(a), find(b)
                        if ra != rb:
                            parent[rb] = ra
                    plug_roots = [find(tok) for tok in new_tokens]
                    closed = {find(tok) for tok in range(n_tokens)} - set(plug_roots)
                    if closed and not (vi == vertices - 1 and len(closed) == 1
                                       and not new_frontier):
                        continue
                    mapping = {}
                    new_state = []
                    for root in plug_roots:
                        if root not in mapping:
                            mapping[root] = len(mapping)
                        new_state.append(mapping[root])
                    outcomes.append(tuple(new_state))
                transition_cache[key] = outcomes
            for new_state in outcomes:
                ndp[new_state] = (ndp[new_state] + count) % mod
        dp = ndp
        processed = new_processed
        cur_frontier = new_frontier
    return dp.get((), 0)

def solve():
    return _count(6, 10, 10 ** 10)

if __name__ == "__main__":
    print(solve())

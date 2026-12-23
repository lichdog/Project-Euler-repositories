"""Problem 907: Number of towers using all n cups with nesting, base-to-base and rim-to-rim stacking, for n=10^7.
Approach: A tower is a directed Hamiltonian path on cups 1..n where adjacent cups differ by 1 (nesting, same orientation, direction forced) or 2 (base/rim, opposite orientations). Counting such paths by a profile plug DP over cup sizes gives a finite-state transfer matrix (56 states); the state vector is raised to the required power by binary exponentiation modulo 1e9+7, with a special final transition.
Answer: 196808901
Link: https://projecteuler.net/problem=907
"""
from collections import defaultdict

import numpy as np

MOD = 1_000_000_007


def _canonical(active):
    mp = {}
    out = []
    for o, deg, role, seg in active:
        if deg == 2:
            out.extend([o, deg, 0, -1])
        else:
            if seg not in mp:
                mp[seg] = len(mp)
            out.extend([o, deg, role, mp[seg]])
    return tuple(out)


def _initial_states():
    states = defaultdict(int)
    for o1 in (0, 1):
        for o2 in (0, 1):
            states[_canonical([[o1, 0, 3, 0], [o2, 0, 3, 1]])] += 1
            if o1 == o2:
                roles = [2, 1] if o1 == 0 else [1, 2]
                states[_canonical([[o1, 1, roles[0], 0],
                                   [o2, 1, roles[1], 0]])] += 1
    return states


def _transitions(state, is_final=False):
    """Add the next cup; active cups are the previous two sizes.

    State entries are (orientation, degree, role, segment label) for the
    two active cups; role 1=head, 2=tail, 3=both (isolated), 0=internal.
    """
    o1, d1, r1, l1, o2, d2, r2, l2 = state
    segs = {}
    for i, (o, d, r, l) in enumerate([(o1, d1, r1, l1), (o2, d2, r2, l2)]):
        if d == 2:
            continue
        if l not in segs:
            segs[l] = [-1, -1]
        if r == 1:
            segs[l][0] = i
        elif r == 2:
            segs[l][1] = i
        elif r == 3:
            segs[l] = [i, i]
    results = []
    for oc in (0, 1):
        e2_opts = [None] + ([(0, 2), (2, 0)] if o1 != oc else [])
        e1_opts = [None] + ([(2, 1) if oc == 0 else (1, 2)] if o2 == oc else [])
        for e2 in e2_opts:
            for e1 in e1_opts:
                degs = [d1, d2, 0]
                orients = [o1, o2, oc]
                seg_copy = {k: v[:] for k, v in segs.items()}
                vseg = [l1 if d1 < 2 else None, l2 if d2 < 2 else None, 100]
                seg_copy[100] = [2, 2]
                ok = True
                for edge in (e2, e1):
                    if edge is None:
                        continue
                    x, y = edge
                    if degs[x] >= 2 or degs[y] >= 2:
                        ok = False
                        break
                    sx, sy = vseg[x], vseg[y]
                    if sx is None or sy is None or sx == sy:
                        ok = False
                        break
                    if seg_copy[sx][1] != x or seg_copy[sy][0] != y:
                        ok = False
                        break
                    seg_copy[sx] = [seg_copy[sx][0], seg_copy[sy][1]]
                    del seg_copy[sy]
                    for v in range(3):
                        if vseg[v] == sy:
                            vseg[v] = sx
                    degs[x] += 1
                    degs[y] += 1
                if not ok or degs[0] == 0:
                    continue
                if degs[0] == 1:
                    s = vseg[0]
                    head, tail = seg_copy[s]
                    other = tail if head == 0 else head
                    if other == -1 and not is_final:
                        continue
                    if head == 0:
                        seg_copy[s][0] = -1
                    else:
                        seg_copy[s][1] = -1
                completed = [s for s, (h, t) in seg_copy.items()
                             if h == -1 and t == -1]
                if completed and not (is_final and len(seg_copy) == 1):
                    continue
                active = []
                for i in (1, 2):
                    if degs[i] == 2:
                        active.append([orients[i], 2, 0, None])
                    elif degs[i] == 0:
                        active.append([orients[i], 0, 3, vseg[i]])
                    else:
                        s = vseg[i]
                        head, tail = seg_copy[s]
                        role = 1 if head == i else 2
                        active.append([orients[i], 1, role, s])
                results.append(_canonical(active))
    return results


def _is_valid_final(state):
    d1, d2 = state[1], state[5]
    if d1 == 1 and d2 == 1 and state[3] == state[7]:
        return True
    return (d1, d2) in [(1, 2), (2, 1), (2, 2)]


def _matmul_mod(a, b):
    """Matrix product modulo MOD via 15-bit splitting (int64-safe)."""
    a0 = a & 0x7FFF
    a1 = a >> 15
    b0 = b & 0x7FFF
    b1 = b >> 15
    return (a0 @ b0 + ((a0 @ b1 + a1 @ b0) << 15)
            + ((a1 @ b1) << 30)) % MOD


def solve(n=10**7):
    if n == 1:
        return 2
    initial = _initial_states()
    if n == 2:
        return sum(c for s, c in initial.items()
                   if s[1] == 1 and s[5] == 1 and s[3] == s[7])
    # Collect the closure of states under non-final transitions.
    states = list(initial.keys())
    index = {s: i for i, s in enumerate(states)}
    trans = {}
    i = 0
    while i < len(states):
        s = states[i]
        lst = _transitions(s, is_final=False)
        trans[s] = lst
        for ns in lst:
            if ns not in index:
                index[ns] = len(states)
                states.append(ns)
        i += 1
    size = len(states)
    mat = np.zeros((size, size), dtype=np.int64)
    for s, lst in trans.items():
        for ns in lst:
            mat[index[s], index[ns]] += 1
    vec = np.zeros(size, dtype=np.int64)
    for s, c in initial.items():
        vec[index[s]] = c
    # Apply mat^(n-3): non-final steps add cups 3..n-1.
    exp = n - 3
    base = mat
    while exp:
        if exp & 1:
            vec = _matmul_mod(vec.reshape(1, -1), base).reshape(-1)
        exp >>= 1
        if exp:
            base = _matmul_mod(base, base)
    total = 0
    for s in states:
        cnt = int(vec[index[s]])
        if cnt == 0:
            continue
        final_count = sum(1 for ns in _transitions(s, is_final=True)
                          if _is_valid_final(ns))
        total = (total + cnt * final_count) % MOD
    return total


if __name__ == "__main__":
    print(solve())

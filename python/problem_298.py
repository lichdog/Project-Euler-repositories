"""Problem 298: Expected absolute score difference between two memory strategies over fifty random calls.
Approach: Dynamic programming over canonical states of the two ordered memories, relabelling numbers by first appearance, carrying the distribution of the score difference.
Answer: 1.76882294
"""

def _canonical(lru, fifo):
    mapping = {}
    out = []
    for seq in (lru, fifo):
        lst = []
        for x in seq:
            if x not in mapping:
                mapping[x] = len(mapping)
            lst.append(mapping[x])
        out.append(tuple(lst))
    return tuple(out)

def _transitions(state):
    lru, fifo = state
    present = sorted(set(lru) | set(fifo))
    calls = [(x, 1) for x in present]
    unseen = 10 - len(present)
    if unseen:
        calls.append(((max(present) + 1) if present else 0, unseen))
    res = {}
    for x, weight in calls:
        lhit, rhit = x in lru, x in fifo
        nl = list(lru)
        if lhit:
            nl.remove(x)
            nl.append(x)
        else:
            if len(nl) == 5:
                nl.pop(0)
            nl.append(x)
        nf = list(fifo)
        if not rhit:
            if len(nf) == 5:
                nf.pop(0)
            nf.append(x)
        key = (_canonical(tuple(nl), tuple(nf)), int(lhit) - int(rhit))
        res[key] = res.get(key, 0) + weight / 10
    return res

def solve():
    dp = {((), ()): {0: 1.0}}
    cache = {}
    for _ in range(50):
        ndp = {}
        for state, dist in dp.items():
            if state not in cache:
                cache[state] = _transitions(state)
            for (ns, delta), prob in cache[state].items():
                nd = ndp.setdefault(ns, {})
                for diff, p in dist.items():
                    nd[diff + delta] = nd.get(diff + delta, 0) + p * prob
        dp = ndp
    expected = sum(abs(d) * p for dist in dp.values() for d, p in dist.items())
    return f"{expected:.8f}"

if __name__ == "__main__":
    print(solve())

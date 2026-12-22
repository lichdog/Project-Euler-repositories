"""Problem 152: Count ways to write 1/2 as a sum of distinct reciprocal squares with denominators from 2 to 80.
Approach: Eliminate denominators using p-adic constraints on the highest prime-power level, then meet-in-the-middle on the survivors with exact integer scaling.
Answer: 301
"""
from collections import Counter
from math import lcm
def solve():
    candidates = set(range(2, 81))
    primes = [p for p in range(3, 81) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
    def exponent(k, p):
        e = 0
        while k % p == 0:
            k //= p
            e += 1
        return e
    while True:
        bad = set()
        for p in primes:
            levels = {}
            for k in candidates:
                e = exponent(k, p)
                if e:
                    levels.setdefault(e, []).append(k)
            if not levels:
                continue
            e = max(levels)
            ks = levels[e]
            residues = [pow(k // p ** e, -2, p * p) for k in ks]
            for i, k in enumerate(ks):
                reachable = {0}
                for j, r in enumerate(residues):
                    if j != i:
                        reachable |= {(x + r) % (p * p) for x in list(reachable)}
                if (-residues[i]) % (p * p) not in reachable:
                    bad.add(k)
        if not bad:
            break
        candidates -= bad
    cand = sorted(candidates)
    scale = 1
    for k in cand:
        scale = lcm(scale, k)
    values = [scale * scale // (k * k) for k in cand]
    target = scale * scale // 2
    def subset_sums(vals):
        sums = [0]
        for v in vals:
            sums += [s + v for s in sums]
        return sums
    half = len(values) // 2
    left = Counter(subset_sums(values[:half]))
    return sum(left[target - s] for s in subset_sums(values[half:]))
if __name__ == "__main__":
    print(solve())

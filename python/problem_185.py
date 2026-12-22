"""Problem 185: Find the 16-digit secret sequence consistent with the given Number Mind guesses and hit counts.
Approach: Constraint propagation on digit domains stored as bitmasks: a guess whose forced hits already reach its score bans its digit elsewhere, and a guess whose possible hits equal its score forces them. Branch on the guess with the fewest choices for which positions are its hits.
Answer: 4640261571849533
"""
import itertools
from math import comb

CLUES = [
    ("5616185650518293", 2), ("3847439647293047", 1),
    ("5855462940810587", 3), ("9742855507068353", 3),
    ("4296849643607543", 3), ("3174248439465858", 1),
    ("4513559094146117", 2), ("7890971548908067", 3),
    ("8157356344118483", 1), ("2615250744386899", 2),
    ("8690095851526254", 3), ("6375711915077050", 1),
    ("6913859173121360", 1), ("6442889055042768", 2),
    ("2321386104303845", 0), ("2326509471271448", 2),
    ("5251583379644322", 2), ("1748270476758276", 3),
    ("4895722652190306", 1), ("3041631117224635", 3),
    ("1841236454324589", 3), ("2659862637316867", 2),
]
BITS = [[1 << int(ch) for ch in guess] for guess, _ in CLUES]
SCORES = [score for _, score in CLUES]

def propagate(dom):
    changed = True
    while changed:
        changed = False
        for t in range(len(CLUES)):
            bits = BITS[t]
            forced = 0
            possible = []
            for i in range(16):
                if dom[i] == bits[i]:
                    forced += 1
                elif dom[i] & bits[i]:
                    possible.append(i)
            need = SCORES[t] - forced
            if need < 0 or need > len(possible):
                return False
            if need == 0:
                for i in possible:
                    dom[i] &= ~bits[i]
                    changed = True
                    if not dom[i]:
                        return False
            elif need == len(possible):
                for i in possible:
                    dom[i] = bits[i]
                    changed = True
    return True

def search(dom, seen):
    dom = dom[:]
    if not propagate(dom):
        return None
    key = tuple(dom)
    if key in seen:
        return None
    seen.add(key)
    if all(d & (d - 1) == 0 for d in dom):
        return "".join(str(d.bit_length() - 1) for d in dom)
    best = None
    for t in range(len(CLUES)):
        bits = BITS[t]
        forced = 0
        cand = []
        for i in range(16):
            if dom[i] == bits[i]:
                forced += 1
            elif dom[i] & bits[i]:
                cand.append(i)
        if cand:
            options = comb(len(cand), SCORES[t] - forced)
            if best is None or options < best[0]:
                best = (options, t, cand, SCORES[t] - forced)
    if best is None:
        i = next(i for i in range(16) if dom[i] & (dom[i] - 1))
        for d in range(10):
            if dom[i] >> d & 1:
                dom2 = dom[:]
                dom2[i] = 1 << d
                result = search(dom2, seen)
                if result:
                    return result
        return None
    _, t, cand, need = best
    bits = BITS[t]
    for subset in itertools.combinations(cand, need):
        dom2 = dom[:]
        chosen = set(subset)
        for i in cand:
            if i in chosen:
                dom2[i] = bits[i]
            else:
                dom2[i] &= ~bits[i]
        result = search(dom2, seen)
        if result:
            return result
    return None

def solve():
    return search([(1 << 10) - 1] * 16, set())
if __name__ == "__main__":
    print(solve())

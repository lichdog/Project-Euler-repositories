"""Problem 1014: Find the block containing CGJLV in the Steiner system S(5,8,24).
Approach: The weight-8 words of the extended binary Golay code (built from
the cyclic generator polynomial x^11+x^9+x^7+x^6+x^5+x+1 plus a parity bit)
form an S(5,8,24); this is verified by checking that their 5-subsets are
all distinct and cover all C(24,5) of them.  A backtracking search finds a
relabelling mapping the eleven given blocks to Golay blocks, pruning with
candidate-block bitmasks.  The unique Golay block containing the image of
CGJLV is then mapped back.
Answer: CFGJLMVW
Link: https://projecteuler.net/problem=1014
"""
import itertools
import sys

GIVEN = (
    "ABCDKMPR ABJKLMNW ACIOQTUW ADFMPQTU AEFNPTVX AEFQRSTW "
    "AEGIMQSU BDEKORUX BEFGHIKU DEFHKOSW FHIJKRST"
).split()
QUERY = set("CGJLV")


def golay_blocks():
    g = sum(1 << i for i in (0, 1, 5, 6, 7, 9, 11))
    blocks = []
    for msg in range(1 << 12):
        code = 0
        m, bit = msg, 0
        while m:
            if m & 1:
                code ^= g << bit
            m >>= 1
            bit += 1
        if bin(code).count("1") % 2:
            code |= 1 << 23
        if bin(code).count("1") == 8:
            blocks.append(code)
    return blocks


def solve():
    blocks = golay_blocks()
    assert len(blocks) == 759
    # Verify the Steiner property S(5,8,24).
    seen = set()
    for block in blocks:
        pts = [i for i in range(24) if block >> i & 1]
        for sub in itertools.combinations(pts, 5):
            assert sub not in seen
            seen.add(sub)
    assert len(seen) == 42504  # C(24,5)

    given_sets = [set(b) for b in GIVEN]
    points = [chr(ord("A") + i) for i in range(24)]
    degree = {p: sum(p in s for s in given_sets) for p in points}
    order = sorted(points, key=lambda p: -degree[p])
    all_mask = (1 << len(blocks)) - 1
    contains = []
    not_contains = []
    for x in range(24):
        mask = 0
        for i, b in enumerate(blocks):
            if b >> x & 1:
                mask |= 1 << i
        contains.append(mask)
        not_contains.append(all_mask ^ mask)

    sys.setrecursionlimit(10000)
    assign = {}
    used = [0]

    def rec(idx, cands):
        if idx == 24:
            return dict(assign)
        p = order[idx]
        for x in range(24):
            if used[0] >> x & 1:
                continue
            new_cands = []
            ok = True
            for bi, s in enumerate(given_sets):
                c = cands[bi] & (contains[x] if p in s else not_contains[x])
                if c == 0:
                    ok = False
                    break
                new_cands.append(c)
            if not ok:
                continue
            assign[p] = x
            used[0] |= 1 << x
            result = rec(idx + 1, new_cands)
            if result is not None:
                return result
            del assign[p]
            used[0] &= ~(1 << x)
        return None

    sol = rec(0, [all_mask] * len(given_sets))
    assert sol is not None
    block_set = set(blocks)
    for s in given_sets:
        assert sum(1 << sol[p] for p in s) in block_set
    qmask = sum(1 << sol[p] for p in QUERY)
    cand = [b for b in blocks if b & qmask == qmask]
    assert len(cand) == 1
    inv = {x: p for p, x in sol.items()}
    return "".join(sorted(inv[x] for x in range(24) if cand[0] >> x & 1))


if __name__ == "__main__":
    print(solve())

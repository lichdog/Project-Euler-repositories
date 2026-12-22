"""Problem 194: Find the last eight digits of the number of coloured configurations with 25 units of type A, 75 of type B and 1984 colours.
Approach: Units glued along a vertical edge pass on only an ordered pair of distinct colours, so each unit multiplies the count by a factor depending only on its type and the number of colours; compute those factors by enumerating colourings of one unit up to renaming of the new colours, then multiply by the binomial choice of unit order.
Answer: 61190912
"""
from math import comb, perm

# vertices 0,1: left edge; 2,3: right edge; 4,5,6: upper, middle, lower inner
EDGES = [(0, 2), (0, 1), (2, 3), (0, 4), (2, 4), (1, 6), (3, 6), (4, 5), (5, 6)]

def unit_factor(colours, has_bottom):
    edges = EDGES + ([(1, 3)] if has_bottom else [])
    adj = [[] for _ in range(7)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    # labels 0 and 1 are the fixed left-edge colours; labels >= 2 are new
    # colours, introduced in canonical order and weighted by perm(colours-2, k)
    label = [0, 1] + [-1] * 5
    total = 0
    def rec(v, new_colours):
        nonlocal total
        if v == 7:
            total += perm(colours - 2, new_colours)
            return
        used = {label[u] for u in adj[v] if label[u] >= 0}
        for lab in range(new_colours + 3):
            if lab in used:
                continue
            label[v] = lab
            rec(v + 1, new_colours + (1 if lab == new_colours + 2 else 0))
            label[v] = -1
    rec(2, 0)
    return total

def solve():
    colours = 1984
    mod = 10 ** 8
    a_factor = unit_factor(colours, True)
    b_factor = unit_factor(colours, False)
    result = comb(100, 25) * colours * (colours - 1)
    result = result * pow(a_factor, 25, mod) % mod
    result = result * pow(b_factor, 75, mod) % mod
    return f"{result:08d}"
if __name__ == "__main__":
    print(solve())

"""Problem 44: Find the smallest difference of a pentagonal pair whose sum and difference are both pentagonal.
Approach: Generate pentagonals, scan pairs with pruning against the best difference found so far.
Answer: 5482660
"""

def solve():
    pent = [n * (3 * n - 1) // 2 for n in range(1, 10001)]
    pent_set = set(pent)
    best = None
    for k in range(len(pent)):
        for j in range(k - 1, -1, -1):
            diff = pent[k] - pent[j]
            if best is not None and diff >= best:
                break
            if diff in pent_set and pent[k] + pent[j] in pent_set:
                best = diff
    return best

if __name__ == "__main__":
    print(solve())

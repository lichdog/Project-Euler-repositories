"""Problem 103: Find the optimum special sum set of size seven, written as a concatenated string.
Approach: Depth-first search over increasing sets with sum at most 255, pruning on colliding subset sums and on the size-versus-sum inequalities.
Answer: 20313839404245
"""


def solve():
    best = [256, None]

    def search(chosen, subset_sums):
        if len(chosen) == 7:
            # Larger subsets must have larger sums: checking adjacent sizes
            # with the smallest/largest elements is enough.
            if all(sum(chosen[:m + 1]) > sum(chosen[7 - m:]) for m in (1, 2, 3)):
                if sum(chosen) < best[0]:
                    best[0] = sum(chosen)
                    best[1] = tuple(chosen)
            return
        remaining = 7 - len(chosen)
        value = chosen[-1] + 1 if chosen else 1
        while True:
            if sum(chosen) + sum(range(value, value + remaining)) >= best[0]:
                break
            if len(chosen) == 4 and sum(chosen) <= 3 * value + 3:
                break
            if len(chosen) == 5 and sum(chosen[:3]) <= 2 * value + 1:
                break
            if len(chosen) == 6 and sum(chosen[:2]) <= value:
                break
            new_sums = [value + s for s in subset_sums]
            if len(set(new_sums)) == len(new_sums) and not subset_sums.intersection(new_sums):
                search(chosen + [value], subset_sums.union(new_sums))
            value += 1

    search([], {0})
    return "".join(map(str, best[1]))


if __name__ == "__main__":
    print(solve())

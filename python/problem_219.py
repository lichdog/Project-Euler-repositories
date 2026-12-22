"""Problem 219: Find the cheapest prefix-free code of size 10^9 when a 0 bit costs 1 and a 1 bit costs 4.
Approach: Grow the code by repeatedly expanding a cheapest leaf into children costing 1 and 4 more; grouping leaves by cost level makes each level a single step, with a partial expansion at the final level.
Answer: 64564225042
"""
def solve():
    target = 10 ** 9
    leaves = {0: 1}
    size = 1
    total = 0
    cost = 0
    while size < target:
        count = leaves.pop(cost, 0)
        if count:
            expand = min(count, target - size)
            total += expand * (cost + 5)
            size += expand
            if expand < count:
                leaves[cost] = count - expand
            leaves[cost + 1] = leaves.get(cost + 1, 0) + expand
            leaves[cost + 4] = leaves.get(cost + 4, 0) + expand
        cost += 1
    return total
if __name__ == "__main__":
    print(solve())

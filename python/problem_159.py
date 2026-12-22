"""Problem 159: Sum the maximum digital-root sum over all factorisations of each integer below one million.
Approach: Sieve-like dynamic programming in increasing order, splitting off a factor no larger than the remaining cofactor.
Answer: 14489159
"""
def solve():
    limit = 1000000
    digital_root = [0] * limit
    for i in range(1, limit):
        digital_root[i] = 1 + (i - 1) % 9
    best = digital_root[:]
    for cofactor in range(2, limit):
        base = best[cofactor]
        max_factor = min(cofactor, (limit - 1) // cofactor)
        for factor in range(2, max_factor + 1):
            value = base + digital_root[factor]
            n = factor * cofactor
            if value > best[n]:
                best[n] = value
    return sum(best[2:])
if __name__ == "__main__":
    print(solve())

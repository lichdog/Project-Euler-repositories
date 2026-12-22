"""Problem 88: Sum the distinct minimal product-sum numbers for set sizes 2 through 12000.
Approach: DFS over nondecreasing factors; ones pad the set so k = product - sum + factor count.
Answer: 7587457
"""
def solve():
    limit = 12000
    best = [10**18] * (limit + 1)
    def search(start, product, total, count):
        k = product - total + count
        if count >= 2 and k <= limit and product < best[k]:
            best[k] = product
        for factor in range(start, 2 * limit // product + 1):
            search(factor, product * factor, total + factor, count + 1)
    search(2, 1, 0, 0)
    return sum(set(best[2:]))
if __name__ == "__main__":
    print(solve())

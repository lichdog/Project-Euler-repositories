"""Problem 31: Count ways to make 200 pence from standard British coin denominations.
Approach: Classic coin-change dynamic programming, iterating coins in the outer loop to avoid permutations.
Answer: 73682
"""

def solve():
    ways = [0] * 201
    ways[0] = 1
    for coin in (1, 2, 5, 10, 20, 50, 100, 200):
        for amount in range(coin, 201):
            ways[amount] += ways[amount - coin]
    return ways[200]

if __name__ == "__main__":
    print(solve())

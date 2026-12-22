"""Problem 140: Sum the first thirty modified Fibonacci golden nuggets.
Approach: The discriminant condition becomes u^2-5m^2=44 with u=5n+7; generate its two seed orbits under multiplication by (3+sqrt(5))/2 and collect n in order.
Answer: 5673835352990
"""
def solve():
    nuggets = []
    for u, m in [(7, 1), (8, 2)]:
        for _ in range(40):
            u, m = (3 * u + 5 * m) // 2, (u + 3 * m) // 2
            if u > 7 and u % 5 == 2:
                nuggets.append((u - 7) // 5)
    nuggets.sort()
    return sum(nuggets[:30])
if __name__ == "__main__":
    print(solve())

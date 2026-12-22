"""Problem 138: Sum the equal sides of the twelve smallest special isosceles triangles.
Approach: Completing the square gives X^2-5Y^2=-4 with Y twice the equal side; successive solutions come from multiplying by 9+4*sqrt(5).
Answer: 1118049290473932
"""
def solve():
    x, y = 4, 2  # degenerate solution, base 0
    total = 0
    found = 0
    while found < 12:
        x, y = 9 * x + 20 * y, 4 * x + 9 * y
        if y % 2 == 0 and ((x + 4) % 5 == 0 or (x - 4) % 5 == 0):
            total += y // 2
            found += 1
    return total
if __name__ == "__main__":
    print(solve())

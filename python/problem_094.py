"""Problem 94: Sum perimeters up to a billion of almost-equilateral integer-area triangles.
Approach: The area condition reduces to the Pell equation p^2 - 3h^2 = 1; generate its solutions.
Answer: 518408346
"""
def solve():
    total = 0
    p, h = 1, 0
    while True:
        p, h = 2 * p + 3 * h, p + 2 * h
        for numerator, offset in ((2 * p + 1, 1), (2 * p - 1, -1)):
            if numerator % 3:
                continue
            a = numerator // 3
            perimeter = 3 * a + offset
            if a > 1 and perimeter <= 1_000_000_000:
                total += perimeter
        if 2 * p - 1 > 3 * 1_000_000_000:
            break
    return total
if __name__ == "__main__":
    print(solve())

"""Problem 190: Sum the integer parts of the maximum weighted products for m from 2 to 15.
Approach: Lagrange multipliers give x_i proportional to i, namely x_i = 2i/(m+1) under the sum constraint; evaluate the product directly.
Answer: 371048281
"""
import math

def solve():
    total = 0
    for m in range(2, 16):
        product = 1.0
        for i in range(1, m + 1):
            product *= (2 * i / (m + 1)) ** i
        total += math.floor(product)
    return total
if __name__ == "__main__":
    print(solve())

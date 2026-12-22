"""Problem 318: Sum of minimal n giving at least 2011 leading nines in the fractional part of (sqrt(p)+sqrt(q))^(2n), over p<q, p+q<=2011. https://projecteuler.net/problem=318
Approach: With beta = (sqrt(q)-sqrt(p))^2, the fractional part is 1-beta^n exactly when beta<1, and the number of leading nines is floor(-n log10(beta)); hence the minimal n is ceil(2011 / (-log10(beta))), summed over the admissible pairs.
Answer: 709313889
"""
import math

def solve():
    total = 0
    for p in range(1, 2011):
        q_max = min(2011 - p, int((math.sqrt(p) + 1) ** 2) + 1)
        for q in range(p + 1, q_max + 1):
            if math.sqrt(q) - math.sqrt(p) >= 1:
                continue
            beta = (math.sqrt(q) - math.sqrt(p)) ** 2
            total += math.ceil(2011 / (-math.log10(beta)) - 1e-12)
    return total

if __name__ == "__main__":
    print(solve())

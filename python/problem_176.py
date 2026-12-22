"""Problem 176: Find the smallest integer that is a leg of exactly 47547 integer right triangles.
Approach: For even leg 2m the triangle count is (d(m^2)-1)/2, so d(m^2) must be 95095; search all factorisations of 95095 into odd factors, turn them into exponents, assign the largest exponents to the smallest primes, and also check the odd-leg case.
Answer: 96818198400000
"""
from math import prod

def best_with_primes(primes):
    target = 2 * 47547 + 1
    best = None
    def search(remaining, start, factors):
        nonlocal best
        if remaining == 1:
            exponents = sorted(((f - 1) // 2 for f in factors), reverse=True)
            value = prod(p ** e for p, e in zip(primes, exponents))
            if best is None or value < best:
                best = value
            return
        f = start
        while f * f <= remaining:
            if remaining % f == 0:
                factors.append(f)
                search(remaining // f, f, factors)
                factors.pop()
            f += 2
        factors.append(remaining)
        search(1, remaining, factors)
        factors.pop()
    search(target, 3, [])
    return best

def solve():
    even_leg = 2 * best_with_primes([2, 3, 5, 7, 11, 13])
    odd_leg = best_with_primes([3, 5, 7, 11, 13, 17])
    return min(even_leg, odd_leg)
if __name__ == "__main__":
    print(solve())

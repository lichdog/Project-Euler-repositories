"""Problem 248: Find the 150000th positive integer n with phi(n) equal to 13 factorial.
Approach: Every prime divisor p of n satisfies p-1 dividing 13!, giving a short candidate list. Depth-first search over those primes in descending order, dividing the remaining totient target by each prime power's contribution (p-1)p^(e-1); a factor 2^1, contributing 1, is added at the end when unused. Sort the solutions and pick the requested one.
Answer: 23507044290
"""
import math

def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def solve():
    target = math.factorial(13)
    divisors = set()
    for d in range(1, int(target ** 0.5) + 1):
        if target % d == 0:
            divisors.add(d)
            divisors.add(target // d)
    candidates = sorted(d + 1 for d in divisors if _is_prime(d + 1))
    solutions = []

    def search(remaining, index, n):
        if remaining == 1:
            solutions.append(n)
            if index >= 0:
                solutions.append(2 * n)
            return
        for i in range(index, -1, -1):
            p = candidates[i]
            if p - 1 > remaining or remaining % (p - 1):
                continue
            contribution = p - 1
            power = p
            while remaining % contribution == 0:
                search(remaining // contribution, i - 1, n * power)
                contribution *= p
                power *= p

    search(target, len(candidates) - 1, 1)
    solutions.sort()
    return solutions[149999]

if __name__ == "__main__":
    print(solve())

"""Problem 41: Find the largest pandigital prime.
Approach: Only 7-digit and 4-digit pandigitals escape divisibility by 3; test 7-digit permutations in descending order.
Answer: 7652413
"""
from itertools import permutations
from math import isqrt

def is_prime(n):
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))

def solve():
    for perm in permutations("7654321"):
        n = int("".join(perm))
        if is_prime(n):
            return n
    return 0

if __name__ == "__main__":
    print(solve())

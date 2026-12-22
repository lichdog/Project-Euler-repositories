"""Problem 129: Find the least n coprime to 10 whose repunit length exceeds one million.
Approach: Writing n=3^a*m with 3 not dividing m, the length is lcm(3^a, order of 10 modulo m), which is at most n; search upward from one million, factoring each candidate.
Answer: 1000023
"""
from math import gcd, isqrt, lcm
def prime_factors(n):
    factors = {}
    divisor = 2
    while divisor <= isqrt(n):
        while n % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            n //= divisor
        divisor += 1 if divisor == 2 else 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors
def repunit_length(n):
    power_of_three = 1
    while n % 3 == 0:
        n //= 3
        power_of_three *= 3
    if n == 1:
        return power_of_three
    phi = n
    for p in prime_factors(n):
        phi -= phi // p
    order = phi
    for p in prime_factors(phi):
        while order % p == 0 and pow(10, order // p, n) == 1:
            order //= p
    return lcm(power_of_three, order)
def solve():
    n = 1000001
    while True:
        if gcd(n, 10) == 1 and repunit_length(n) > 1000000:
            return n
        n += 1
if __name__ == "__main__":
    print(solve())

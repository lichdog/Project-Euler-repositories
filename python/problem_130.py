"""Problem 130: Sum the first 25 composite n coprime to 10 whose repunit length divides n-1.
Approach: Sieve smallest prime factors, compute each repunit length as lcm(3^a, order of 10 modulo the part coprime to 3), and test divisibility.
Answer: 149253
"""
from math import gcd, lcm
def solve():
    limit = 100000
    smallest = [0] * (limit + 1)
    primes = []
    for n in range(2, limit + 1):
        if smallest[n] == 0:
            smallest[n] = n
            primes.append(n)
        for p in primes:
            if p > smallest[n] or n * p > limit:
                break
            smallest[n * p] = p
    def factorize(n):
        factors = {}
        while n > 1:
            p = smallest[n]
            factors[p] = factors.get(p, 0) + 1
            n //= p
        return factors
    def repunit_length(n):
        power_of_three = 1
        while n % 3 == 0:
            n //= 3
            power_of_three *= 3
        if n == 1:
            return power_of_three
        phi = n
        for p in factorize(n):
            phi -= phi // p
        order = phi
        for p in factorize(phi):
            while order % p == 0 and pow(10, order // p, n) == 1:
                order //= p
        return lcm(power_of_three, order)
    total = 0
    found = 0
    for n in range(4, limit + 1):
        if smallest[n] != n and gcd(n, 10) == 1 and (n - 1) % repunit_length(n) == 0:
            total += n
            found += 1
            if found == 25:
                return total
    raise ValueError("bound too small")
if __name__ == "__main__":
    print(solve())

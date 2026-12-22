"""Problem 157: Count solutions of 1/a + 1/b = p/10^n with a at most b, for n from 1 to 9.
Approach: Write a and b with their gcd removed; the reduced parts must be coprime 2-5-smooth numbers whose product divides 10^n, and the gcd can be any divisor of the remaining factor.
Answer: 53490
"""
from math import gcd
def solve():
    sieve = bytearray(b"\x01") * 40001
    primes = []
    for i in range(2, 40001):
        if sieve[i]:
            primes.append(i)
            if i * i <= 40000:
                sieve[i * i:40001:i] = b"\x00" * ((40000 - i * i) // i + 1)
    def divisor_count(value):
        result = 1
        for p in primes:
            if p * p > value:
                break
            if value % p == 0:
                exponent = 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                result *= exponent + 1
        return result * 2 if value > 1 else result
    total = 0
    for n in range(1, 10):
        smooth = [(2 ** i * 5 ** j, i, j) for i in range(n + 1) for j in range(n + 1)]
        for x, ix, jx in smooth:
            for y, iy, jy in smooth:
                if y < x or ix + iy > n or jx + jy > n or gcd(x, y) != 1:
                    continue
                total += divisor_count(10 ** n * (x + y) // (x * y))
    return total
if __name__ == "__main__":
    print(solve())

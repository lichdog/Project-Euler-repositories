"""Problem 1013: Sum of numbers below 10^15 with 25 divisors whose divisor sum is divisible by 25.
Approach: Exactly 25 divisors means the exponent pattern is 24 or 4+4, so
n = p^24 or n = (pq)^4 with distinct primes p<q and pq < 10^(15/4).
Enumerate those candidates and test sigma(n) mod 25 directly; the smallest
candidate found is the given 13521270961.
Answer: 6991971159155793
Link: https://projecteuler.net/problem=1013
"""


def primes_upto(n):
    sieve = [True] * (n + 1)
    primes = []
    for i in range(2, n + 1):
        if sieve[i]:
            primes.append(i)
            if i * i <= n:
                for j in range(i * i, n + 1, i):
                    sieve[j] = False
    return primes


def solve():
    limit = 10**15
    primes = primes_upto(10000)
    values = []
    for p in primes:
        if p**24 < limit and sum(p**i for i in range(25)) % 25 == 0:
            values.append(p**24)
    for i, p in enumerate(primes):
        sp = sum(p**j for j in range(5))
        for q in primes[i + 1:]:
            if p * q >= 5624:  # (pq)^4 < 10^15
                break
            sq = sum(q**j for j in range(5))
            if (sp * sq) % 25 == 0:
                values.append((p * q) ** 4)
    assert min(values) == 13521270961
    return sum(values)


if __name__ == "__main__":
    print(solve())

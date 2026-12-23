"""Problem 1005: Last nine digits of the product of the median prime list for 2026.
Approach: Lists are subsets of primes summing to the target, in lexicographic
order.  A DP table f[i][s] counts subsets of primes[i:] summing to s, which
allows walking the lexicographic order to the median index
(total-1)//2 (this also implements discarding the last list when the total
is even).  The example target 20 gives (2,7,11).
Answer: 826079755
Link: https://projecteuler.net/problem=1005
"""
import math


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


def median_prime_list(total):
    primes = primes_upto(total)
    f = [[0] * (total + 1) for _ in range(len(primes) + 1)]
    f[len(primes)][0] = 1
    for i in range(len(primes) - 1, -1, -1):
        p = primes[i]
        fi, fn = f[i], f[i + 1]
        for s in range(total + 1):
            fi[s] = fn[s] + (fn[s - p] if s >= p else 0)
    index = (f[0][total] - 1) // 2
    result = []
    rem = total
    start = 0
    while rem > 0:
        for i in range(start, len(primes)):
            p = primes[i]
            if p > rem:
                break
            count = f[i + 1][rem - p]
            if index < count:
                result.append(p)
                rem -= p
                start = i + 1
                break
            index -= count
        else:
            raise AssertionError("median list not found")
    return result


def solve():
    return f"{math.prod(median_prime_list(2026)) % 10**9:09d}"


if __name__ == "__main__":
    assert median_prime_list(20) == [2, 7, 11]
    print(solve())

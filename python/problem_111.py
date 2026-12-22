"""Problem 111: For each digit, sum the ten-digit primes containing the maximum possible number of copies of that digit, then total over digits.
Approach: Try repetition counts from ten downwards, generate the placements of the other digits, and test primality with deterministic Miller-Rabin.
Answer: 612407567715
"""
import itertools


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):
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
    total = 0
    for digit in range(10):
        for repeats in range(10, 0, -1):
            primes = []
            others = [d for d in range(10) if d != digit]
            for positions in itertools.combinations(range(10), 10 - repeats):
                for values in itertools.product(others, repeat=10 - repeats):
                    digits = [digit] * 10
                    for position, value in zip(positions, values):
                        digits[position] = value
                    if digits[0] == 0 or digits[-1] % 2 == 0 or digits[-1] == 5:
                        continue
                    number = int("".join(map(str, digits)))
                    if is_prime(number):
                        primes.append(number)
            if primes:
                total += sum(primes)
                break
    return total


if __name__ == "__main__":
    print(solve())

"""Find the first triangular number with more than five hundred divisors.

Approach: Count divisors from the prime factorisation; split the triangular number into two coprime halves to keep numbers small.
Answer: 76576500
"""
def divisor_count(n):
    count, p = 1, 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        count *= exponent + 1
        p += 1 if p == 2 else 2
    return count * 2 if n > 1 else count

def solve():
    n = 1
    while True:
        # n and n+1 are coprime, and one of them is even.
        a, b = (n // 2, n + 1) if n % 2 == 0 else (n, (n + 1) // 2)
        if divisor_count(a) * divisor_count(b) > 500:
            return n * (n + 1) // 2
        n += 1


if __name__ == "__main__":
    print(solve())

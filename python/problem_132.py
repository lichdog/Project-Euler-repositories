"""Problem 132: Sum the first 40 prime factors of the repunit with 10^9 ones.
Approach: A prime other than 3 divides that repunit exactly when 10^(10^9) = 1 modulo p, and 3 does not divide it; sieve primes in order and test the congruence.
Answer: 843296
"""
def solve():
    limit = 200000
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if is_prime[p]:
            is_prime[p * p::p] = b"\x00" * ((limit - p * p) // p + 1)
    total = 0
    found = 0
    for p in range(2, limit + 1):
        if is_prime[p] and p != 3 and pow(10, 10 ** 9, p) == 1:
            total += p
            found += 1
            if found == 40:
                return total
    raise ValueError("bound too small")
if __name__ == "__main__":
    print(solve())

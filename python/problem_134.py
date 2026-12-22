"""Problem 134: Sum, over consecutive prime pairs from 5 to one million, the least multiple of the larger prime ending in the smaller.
Approach: For each pair solve the congruence for the multiplier using a modular inverse modulo the appropriate power of ten.
Answer: 18613426663617118
"""
def solve():
    limit = 1000000
    is_prime = bytearray(b"\x01") * (limit + 100)
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, int((limit + 100) ** 0.5) + 1):
        if is_prime[p]:
            start = p * p
            is_prime[start::p] = b"\x00" * ((len(is_prime) - 1 - start) // p + 1)
    primes = [n for n in range(5, limit + 100) if is_prime[n]]
    total = 0
    for p, q in zip(primes, primes[1:]):
        if p > limit:
            break
        modulus = 10 ** len(str(p))
        multiplier = (p * pow(q, -1, modulus)) % modulus
        total += q * multiplier
    return total
if __name__ == "__main__":
    print(solve())

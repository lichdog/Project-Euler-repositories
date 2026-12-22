"""Problem 123: Find the least n for which the remainder of (p_n-1)^n + (p_n+1)^n modulo p_n^2 exceeds ten billion.
Approach: Sieve primes in doubling ranges and evaluate the remainder directly with modular exponentiation.
Answer: 21035
"""


def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def solve():
    limit = 100000
    while True:
        for n, p in enumerate(primes_up_to(limit), start=1):
            modulus = p * p
            remainder = (pow(p - 1, n, modulus) + pow(p + 1, n, modulus)) % modulus
            if remainder > 10 ** 10:
                return n
        limit *= 2


if __name__ == "__main__":
    print(solve())

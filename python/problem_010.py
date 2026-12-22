"""Add all primes below two million.

Approach: Sieve of Eratosthenes on a bytearray, then sum the unmarked positions.
Answer: 142913828922
"""
def solve():
    limit = 2_000_000
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if sieve[p]:
            sieve[p*p::p] = b"\x00" * len(sieve[p*p::p])
    return sum(i for i, is_p in enumerate(sieve) if is_p)


if __name__ == "__main__":
    print(solve())

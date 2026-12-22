"""Problem 136: Count n below fifty million with exactly one representation from squares of an arithmetic progression.
Approach: Factorising as in the previous problem, a divisor count shows the unique cases are primes 3 mod 4, 4, 16, and 4 or 16 times an odd prime; count them with a sieve.
Answer: 2544559
"""
def solve():
    limit = 50000000
    size = limit // 2
    is_prime = bytearray(b"\x01") * size  # index i represents 2*i+1
    is_prime[0] = 0
    for i in range(3, int(limit ** 0.5) + 1, 2):
        if is_prime[i // 2]:
            start = i * i // 2
            is_prime[start::i] = b"\x00" * ((size - 1 - start) // i + 1)
    # Primes p = 3 mod 4 have odd index i; the slice copies only those bytes.
    total = is_prime[1::2].count(1)
    total += 2  # n = 4 and n = 16
    total += is_prime[1:(limit // 4) // 2].count(1)   # n = 4p, p odd prime
    total += is_prime[1:(limit // 16) // 2].count(1)  # n = 16p, p odd prime
    return total
if __name__ == "__main__":
    print(solve())

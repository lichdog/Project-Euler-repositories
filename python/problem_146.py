"""Problem 146: Sum n below 150 million for which n^2+1,3,7,9,13,27 are consecutive primes.
Approach: n must be a multiple of 10; mark residue classes modulo small primes that would divide a required term, then Miller-Rabin test the survivors and the intervening offsets.
Answer: 676333270
"""
def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    shifts = 0
    while d % 2 == 0:
        d //= 2
        shifts += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % n == 0:
            continue
        x = pow(base, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(shifts - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True
def solve():
    limit = 150000000
    count = (limit - 1) // 10  # candidates n = 10, 20, ... below the limit
    candidates = bytearray(b"\x01") * count
    offsets = (1, 3, 7, 9, 13, 27)
    sieve_bound = 1000
    is_prime_small = bytearray(b"\x01") * (sieve_bound + 1)
    is_prime_small[0:2] = b"\x00\x00"
    for p in range(2, int(sieve_bound ** 0.5) + 1):
        if is_prime_small[p]:
            is_prime_small[p * p::p] = b"\x00" * ((sieve_bound - p * p) // p + 1)
    for p in range(3, sieve_bound + 1):
        if not is_prime_small[p] or p == 5:
            continue
        forbidden = {(-offset) % p for offset in offsets}
        inverse_10 = pow(10, -1, p)
        for residue in range(p):
            if residue * residue % p in forbidden:
                index = ((residue - 10) * inverse_10) % p
                if index < count:
                    candidates[index::p] = b"\x00" * ((count - 1 - index) // p + 1)
    candidates[0:3] = b"\x01\x01\x01"  # small n where a required term may equal the sieve prime
    total = 0
    index = candidates.find(1)
    while index != -1:
        n = 10 * (index + 1)
        square = n * n
        if all(is_prime(square + offset) for offset in offsets):
            if not any(is_prime(square + offset) for offset in (5, 11, 15, 17, 19, 21, 23, 25)):
                total += n
        index = candidates.find(1, index + 1)
    return total
if __name__ == "__main__":
    print(solve())

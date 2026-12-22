"""Problem 200: Find the 200th prime-proof sqube containing the contiguous digits 200.
Approach: Generate squbes p^2*q^3 below a bound that is doubled until 200 qualifying values are found, keep those containing 200, sort them, and test prime-proofness by changing each digit in turn with a deterministic Miller-Rabin test.
Answer: 229161792008
"""
def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(n + 1) if sieve[i]]

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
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

def prime_proof(n):
    s = str(n)
    for i, ch in enumerate(s):
        for d in "0123456789":
            if d == ch or (i == 0 and d == "0"):
                continue
            if is_prime(int(s[:i] + d + s[i + 1:])):
                return False
    return True

def solve():
    bound = 10 ** 11
    while True:
        primes = primes_upto(int(bound ** 0.5) + 1)
        values = []
        for q in primes:
            q3 = q ** 3
            if 4 * q3 > bound:
                break
            for p in primes:
                if p == q:
                    continue
                v = p * p * q3
                if v > bound:
                    break
                if "200" in str(v):
                    values.append(v)
        found = [v for v in sorted(values) if prime_proof(v)]
        if len(found) >= 200:
            return found[199]
        bound *= 10
if __name__ == "__main__":
    print(solve())

"""Problem 278: Sum, over triples of primes below 5000, the largest integer not representable by the three pairwise products.
Approach: For primes p<q<r the Frobenius number of pq, pr, qr is 2pqr-pq-pr-qr; summing over triples reduces to elementary symmetric sums of all the primes.
Answer: 1228215747273908452
"""

def solve():
    limit = 5000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit:i] = b"\x00" * (((limit - 1 - i * i) // i) + 1)
    e1 = e2 = e3 = 0
    k = 0
    for p in range(limit):
        if sieve[p]:
            e3 += p * e2
            e2 += p * e1
            e1 += p
            k += 1
    return 2 * e3 - (k - 2) * e2

if __name__ == "__main__":
    print(solve())

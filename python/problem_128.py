"""Problem 128: Find the 2000th hexagonal tile having exactly three prime differences to its neighbours.
Approach: Only the first and last tile of each ring can qualify; their prime differences are three linear forms in the ring number, tested with a sieve.
Answer: 14516824220
"""
def solve():
    limit = 2000000
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if is_prime[p]:
            is_prime[p * p::p] = b"\x00" * ((limit - p * p) // p + 1)
    count = 2  # tiles 1 and 2 both qualify
    ring = 2
    while True:
        if is_prime[6 * ring - 1] and is_prime[6 * ring + 1] and is_prime[12 * ring + 5]:
            count += 1
            if count == 2000:
                return 3 * ring * (ring - 1) + 2
        if is_prime[6 * ring - 1] and is_prime[6 * ring + 5] and is_prime[12 * ring - 7]:
            count += 1
            if count == 2000:
                return 3 * ring * (ring + 1) + 1
        ring += 1
if __name__ == "__main__":
    print(solve())

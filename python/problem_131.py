"""Problem 131: Count primes below one million for which n^3+n^2*p is a perfect cube for some n.
Approach: The cube condition forces p to be a difference of consecutive cubes, 3k^2+3k+1; sieve and count prime values of that form.
Answer: 173
"""
def solve():
    limit = 1000000
    is_prime = bytearray(b"\x01") * limit
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if is_prime[p]:
            is_prime[p * p:limit:p] = b"\x00" * ((limit - 1 - p * p) // p + 1)
    count = 0
    k = 1
    while True:
        p = 3 * k * k + 3 * k + 1
        if p >= limit:
            return count
        if is_prime[p]:
            count += 1
        k += 1
if __name__ == "__main__":
    print(solve())

"""Problem 234: Sum the semidivisible numbers up to 999966663333.
Approach: Between consecutive prime squares p^2 and q^2, a number is semidivisible when exactly one of p, q divides it. Sum the multiples of p and of q in each such interval by arithmetic series, subtracting the doubly counted multiple pq when it lies inside.
Answer: 1259187438574927161
"""
def solve(limit=999_966_663_333):
    root = int(limit ** 0.5) + 100
    sieve = bytearray(b"\x01") * (root + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(root ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(root + 1) if sieve[i]]

    def multiple_sum(step, low, high):
        first = (low + step - 1) // step
        last = high // step
        if last < first:
            return 0
        return step * (first + last) * (last - first + 1) // 2

    total = 0
    for p, q in zip(primes, primes[1:]):
        low = p * p + 1
        if low > limit:
            break
        high = min(q * q - 1, limit)
        total += multiple_sum(p, low, high) + multiple_sum(q, low, high)
        if low <= p * q <= high:
            total -= 2 * p * q
    return total

if __name__ == "__main__":
    print(solve())

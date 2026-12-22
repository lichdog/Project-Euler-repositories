"""Problem 175: Find the shortened binary expansion of the smallest n with f(n)/f(n-1) equal to 123456789/987654321, where f counts sums of powers of two used at most twice.
Approach: Consecutive values of f follow the Calkin-Wilf recurrence, so the Euclidean algorithm on the reduced fraction gives the binary run lengths in reverse.
Answer: 1,13717420,8
"""
from math import gcd
def solve():
    p, q = 123456789, 987654321
    common = gcd(p, q)
    p //= common
    q //= common
    operations = []
    while p != q:
        if p > q:
            count = (p - 1) // q
            operations.append((0, count))
            p -= count * q
        else:
            count = (q - 1) // p
            operations.append((1, count))
            q -= count * p
    runs = [1]
    last_bit = 1
    for bit, count in reversed(operations):
        if bit == last_bit:
            runs[-1] += count
        else:
            runs.append(count)
            last_bit = bit
    return ",".join(map(str, runs))
if __name__ == "__main__":
    print(solve())

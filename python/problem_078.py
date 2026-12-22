"""Problem 78: Find the first n whose partition count is divisible by one million.
Approach: Euler's pentagonal-number recurrence for partitions, reduced modulo 10^6.
Answer: 55374
"""
def solve():
    mod = 1_000_000
    # Generalised pentagonal numbers with their recurrence signs, precomputed.
    pents = []
    k = 1
    while k * (3 * k - 1) // 2 <= 100_000:
        sign = 1 if k % 2 else -1
        pents.append((k * (3 * k - 1) // 2, sign))
        pents.append((k * (3 * k + 1) // 2, sign))
        k += 1
    partitions = [1]
    n = 1
    while True:
        total = 0
        for pent, sign in pents:
            if pent > n:
                break
            total += sign * partitions[n - pent]
        value = total % mod
        if value == 0:
            return n
        partitions.append(value)
        n += 1
if __name__ == "__main__":
    print(solve())

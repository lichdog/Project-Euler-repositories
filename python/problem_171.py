"""Problem 171: Find the last nine digits of the sum of positive integers below 10^20 whose squared-digit sum is a perfect square.
Approach: Digit dynamic programming over 20 positions tracking count and sum modulo 10^9 for each possible squared-digit sum.
Answer: 142989277
"""
def solve():
    modulus = 10 ** 9
    max_sum = 20 * 81
    counts = [0] * (max_sum + 1)
    sums = [0] * (max_sum + 1)
    counts[0] = 1
    for _ in range(20):
        new_counts = [0] * (max_sum + 1)
        new_sums = [0] * (max_sum + 1)
        for s, count in enumerate(counts):
            if count:
                for digit in range(10):
                    new_sums[s + digit * digit] = (new_sums[s + digit * digit]
                                                   + sums[s] * 10 + count * digit) % modulus
                    new_counts[s + digit * digit] += count
        counts, sums = new_counts, new_sums
    return sum(sums[s * s] for s in range(41)) % modulus
if __name__ == "__main__":
    print(solve())

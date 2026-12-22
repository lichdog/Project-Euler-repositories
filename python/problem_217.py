"""Problem 217: Find the sum of balanced numbers below 10^47 modulo 3^15.
Approach: For each length, digit DP over the difference between the first-half and last-half digit sums, tracking both the count of prefixes and their value modulo 3^15; the middle digit of odd lengths cancels.
Answer: 6273134
"""
def solve():
    mod = 3 ** 15
    total = 0
    for k in range(1, 48):
        ceil_half = (k + 1) // 2
        offset = 9 * k
        count = [0] * (2 * offset + 1)
        value = [0] * (2 * offset + 1)
        count[offset] = 1
        for i in range(k):
            coeff = (1 if i < ceil_half else 0) - (1 if i >= k - ceil_half else 0)
            new_count = [0] * len(count)
            new_value = [0] * len(count)
            digits = range(1, 10) if i == 0 and k > 1 else range(10)
            for diff in range(len(count)):
                if count[diff] == 0:
                    continue
                for d in digits:
                    nd = diff + coeff * d
                    new_count[nd] += count[diff]
                    new_value[nd] = (new_value[nd] + value[diff] * 10 + count[diff] * d) % mod
            count, value = new_count, new_value
        total = (total + value[offset]) % mod
    return total
if __name__ == "__main__":
    print(solve())

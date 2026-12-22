"""Problem 148: Count entries not divisible by 7 in the first billion rows of Pascal's triangle.
Approach: By Lucas's theorem a row count is the product of base-7 digits plus one; sum that product over all rows below 10^9 with a digit DP.
Answer: 2129970655314432
"""
def solve():
    limit = 10 ** 9
    digits = []
    value = limit
    while value:
        digits.append(value % 7)
        value //= 7
    digits.reverse()
    total = 0
    multiplier = 1
    for position, digit in enumerate(digits):
        remaining = len(digits) - position - 1
        smaller = sum(d + 1 for d in range(digit))
        total += multiplier * smaller * 28 ** remaining
        multiplier *= digit + 1
    return total
if __name__ == "__main__":
    print(solve())

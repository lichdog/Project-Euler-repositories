"""Problem 168: Find the last five digits of the sum of integers below 10^100 that divide their right rotation.
Approach: For each digit length, rotation ratio and last digit, solve the resulting linear equation for the remaining prefix.
Answer: 59206
"""
def solve():
    total = 0
    for digits in range(2, 101):
        for ratio in range(1, 10):
            for last in range(1, 10):
                numerator = last * (10 ** (digits - 1) - ratio)
                denominator = 10 * ratio - 1
                if numerator % denominator:
                    continue
                prefix = numerator // denominator
                if 10 ** (digits - 2) <= prefix < 10 ** (digits - 1):
                    total += 10 * prefix + last
    return total % 100000
if __name__ == "__main__":
    print(solve())

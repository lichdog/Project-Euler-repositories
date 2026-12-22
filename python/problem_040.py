"""Problem 40: Multiply selected digits of the decimal formed by concatenating the positive integers.
Approach: Build the digit string past the millionth place and read off powers-of-ten positions.
Answer: 210
"""

def solve():
    digits = "".join(str(i) for i in range(1, 200000))
    result = 1
    for power in range(7):
        result *= int(digits[10 ** power - 1])
    return result

if __name__ == "__main__":
    print(solve())

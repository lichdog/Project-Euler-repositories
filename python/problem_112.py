"""Problem 112: Find the least number up to which exactly ninety-nine percent of numbers are bouncy.
Approach: Scan upwards, classifying each number by whether its digits ever rise and ever fall, until the proportion hits 99/100 exactly.
Answer: 1587000
"""


def solve():
    bouncy = 0
    n = 0
    while True:
        n += 1
        x, previous = n // 10, n % 10
        rising = falling = True
        while x:
            digit, x = x % 10, x // 10
            if digit > previous:
                rising = False
            elif digit < previous:
                falling = False
            if not rising and not falling:
                break
            previous = digit
        if not rising and not falling:
            bouncy += 1
        if bouncy * 100 == 99 * n:
            return n


if __name__ == "__main__":
    print(solve())

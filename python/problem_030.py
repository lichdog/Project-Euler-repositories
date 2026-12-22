"""Problem 30: Sum numbers that equal the sum of the fifth powers of their digits.
Approach: Six digits bound the search at 6*9^5; test every candidate against precomputed digit powers.
Answer: 443839
"""

def solve():
    powers = [d ** 5 for d in range(10)]
    total = 0
    for n in range(10, 6 * powers[9] + 1):
        s, m = 0, n
        while m:
            s += powers[m % 10]
            if s > n:
                break
            m //= 10
        if s == n:
            total += n
    return total

if __name__ == "__main__":
    print(solve())

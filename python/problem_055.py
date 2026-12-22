"""Count numbers below 10000 that form no palindrome in 50 reverse-add steps.

Approach: simulate reverse-and-add with exact big integers for each start.
Answer: 249
"""


def is_lychrel(n):
    for _ in range(50):
        n += int(str(n)[::-1])
        s = str(n)
        if s == s[::-1]:
            return False
    return True


def solve():
    return sum(1 for n in range(10_000) if is_lychrel(n))


if __name__ == "__main__":
    print(solve())

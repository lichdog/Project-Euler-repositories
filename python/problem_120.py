"""Problem 120: Sum, over a from three to one thousand, the maximum remainder of (a-1)^n + (a+1)^n modulo a^2.
Approach: The remainder is 2an for odd n (and 2 for even n), so the maximum is a(a-1) for odd a and a(a-2) for even a.
Answer: 333082500
"""


def solve():
    return sum(a * (a - 1) if a % 2 else a * (a - 2) for a in range(3, 1001))


if __name__ == "__main__":
    print(solve())

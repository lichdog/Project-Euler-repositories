"""Problem 100: Find the number of blue discs when the probability of two blues is exactly one half, past a trillion discs.
Approach: The condition is a Pell equation; iterate its solutions by the fundamental unit until the total exceeds 10^12.
Answer: 756872327473
"""
def solve():
    x, y = 7, 5
    while True:
        total, blue = (x + 1) // 2, (y + 1) // 2
        if total > 10 ** 12:
            return blue
        x, y = 3 * x + 4 * y, 2 * x + 3 * y
if __name__ == "__main__":
    print(solve())

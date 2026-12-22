"""Problem 43: Sum 0-9 pandigital numbers whose overlapping three-digit windows have prescribed prime divisors.
Approach: Backtracking digit placement, pruning as soon as a completed three-digit window fails its divisibility test.
Answer: 16695334890
"""

DIVISORS = (2, 3, 5, 7, 11, 13, 17)

def solve():
    total = 0
    digits = []
    used = [False] * 10

    def search():
        nonlocal total
        pos = len(digits)
        if pos == 10:
            total += int("".join(map(str, digits)))
            return
        for d in range(10):
            if used[d] or (pos == 0 and d == 0):
                continue
            if pos >= 3:
                window = digits[pos - 2] * 100 + digits[pos - 1] * 10 + d
                if window % DIVISORS[pos - 3] != 0:
                    continue
            digits.append(d)
            used[d] = True
            search()
            digits.pop()
            used[d] = False

    search()
    return total

if __name__ == "__main__":
    print(solve())

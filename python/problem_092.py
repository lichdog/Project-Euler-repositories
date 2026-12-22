"""Problem 92: Count numbers below ten million whose digit-square chain reaches 89.
Approach: Digit DP counts numbers by digit-square sum; each sum's chain fate is resolved once.
Answer: 8581146
"""
def solve():
    counts = [1] + [0] * (81 * 7)
    for _ in range(7):
        new = [0] * len(counts)
        for s, c in enumerate(counts):
            if c:
                for d in range(10):
                    new[s + d * d] += c
        counts = new
    def reaches_89(n):
        while n not in (1, 89):
            n = sum(int(ch) ** 2 for ch in str(n))
        return n == 89
    return sum(c for s, c in enumerate(counts) if s and reaches_89(s))
if __name__ == "__main__":
    print(solve())

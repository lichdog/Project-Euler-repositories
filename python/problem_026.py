"""Problem 26: Find the denominator below 1000 whose unit fraction has the longest repeating decimal cycle.
Approach: Track remainders during long division; the distance between repeated remainders is the cycle length.
Answer: 983
"""

def cycle_length(d):
    seen = {}
    r = 1 % d
    pos = 0
    while r != 0 and r not in seen:
        seen[r] = pos
        r = (r * 10) % d
        pos += 1
    return 0 if r == 0 else pos - seen[r]

def solve():
    return max(range(2, 1000), key=cycle_length)

if __name__ == "__main__":
    print(solve())

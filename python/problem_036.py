"""Problem 36: Sum numbers below one million palindromic in both base 10 and base 2.
Approach: Generate decimal palindromes from their left half and test the binary representation.
Answer: 872187
"""

def solve():
    total = 0
    for half in range(1, 1000):
        s = str(half)
        for cand in (int(s + s[::-1]), int(s + s[-2::-1])):
            if cand < 1_000_000:
                b = bin(cand)[2:]
                if b == b[::-1]:
                    total += cand
    return total

if __name__ == "__main__":
    print(solve())

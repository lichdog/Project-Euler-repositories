"""Problem 47: Find the first of four consecutive integers each having four distinct prime factors.
Approach: Sieve-like marking counts distinct prime factors for all numbers up to a generous bound, then scan runs.
Answer: 134043
"""

def solve():
    limit = 200000
    counts = [0] * limit
    for p in range(2, limit):
        if counts[p] == 0:  # p is prime
            for multiple in range(p, limit, p):
                counts[multiple] += 1
    run = 0
    for n in range(2, limit):
        run = run + 1 if counts[n] == 4 else 0
        if run == 4:
            return n - 3
    return 0

if __name__ == "__main__":
    print(solve())

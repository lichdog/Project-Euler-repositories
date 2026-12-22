"""Problem 225: Find the 124th odd number dividing no term of the Tribonacci sequence starting 1, 1, 1.
Approach: For each odd m, run the sequence modulo m until a term is 0 or the state (1, 1, 1) recurs, which it must since the recurrence is reversible.
Answer: 2009
"""
def divides(m):
    a = b = c = 1
    while True:
        if a % m == 0:
            return True
        a, b, c = b, c, (a + b + c) % m
        if (a, b, c) == (1, 1, 1):
            return False

def solve():
    found = 0
    m = 1
    while True:
        if not divides(m):
            found += 1
            if found == 124:
                return m
        m += 2
if __name__ == "__main__":
    print(solve())

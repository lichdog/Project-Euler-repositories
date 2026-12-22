"""Problem 38: Find the largest 1-9 pandigital formed by concatenating multiples of a starting number.
Approach: The starter has at most four digits; build concatenated products and keep pandigital maxima.
Answer: 932718654
"""

def solve():
    best = 0
    for start in range(1, 10000):
        s = ""
        mult = 1
        while len(s) < 9:
            s += str(start * mult)
            mult += 1
        if len(s) == 9 and set(s) == set("123456789"):
            best = max(best, int(s))
    return best

if __name__ == "__main__":
    print(solve())

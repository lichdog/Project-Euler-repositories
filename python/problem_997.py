"""Problem 997: Count compatible arrangements of indistinguishable dice in a rectangular box.
Approach: The opposite-face pair on one axis must be constant throughout the box; counting those pair patterns and the sign choices satisfying chirality gives (3(2^x+2^y+2^z)-12)2^(x+y+z-1).
Answer: 5765993594880
Link: https://projecteuler.net/problem=997
"""

def f(x, y, z):
    return (3 * ((1 << x) + (1 << y) + (1 << z)) - 12) * (1 << (x + y + z - 1))

def solve():
    return f(9, 10, 11)

if __name__ == "__main__":
    print(solve())

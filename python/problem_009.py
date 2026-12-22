"""Find the product of the Pythagorean triple whose parts add to 1000.

Approach: Loop over the two shorter sides, derive the hypotenuse from the total, and test the square relation.
Answer: 31875000
"""
def solve():
    for a in range(1, 1000):
        for b in range(a + 1, 1000 - a):
            c = 1000 - a - b
            if a * a + b * b == c * c:
                return a * b * c
    raise ValueError("no triplet found")


if __name__ == "__main__":
    print(solve())

"""Problem 139: Count Pythagorean triangles with perimeter below 100 million whose hypotenuse is a multiple of the leg difference.
Approach: Primitive examples have legs differing by 1 and come from the Pell equation u^2-2r^2=-1; each contributes one triangle per allowable scale factor.
Answer: 10057761
"""
def solve():
    limit = 100000000
    u, r = 1, 1  # degenerate solution; next gives the 3-4-5 triangle
    total = 0
    while True:
        u, r = 3 * u + 4 * r, 2 * u + 3 * r
        perimeter = u + r
        if perimeter >= limit:
            return total
        total += (limit - 1) // perimeter
if __name__ == "__main__":
    print(solve())

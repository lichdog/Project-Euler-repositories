"""Problem 218: Count perfect right-angled triangles with hypotenuse at most 10^16 that are not super-perfect.
Approach: A primitive triple has legs m^2 - n^2 and 2mn with m^2 + n^2 a perfect square, so (m, n) is itself a primitive triple leg pair, given by u^2 - v^2 and 2uv in some order; substituting shows the area is a multiple of 84 for every residue pair (u, v) modulo 84, so every perfect triangle is super-perfect and the count is zero.
Answer: 0
"""
def solve():
    for case in range(2):
        for u in range(84):
            for v in range(84):
                if case == 0:
                    m, n = u * u - v * v, 2 * u * v
                else:
                    m, n = 2 * u * v, u * u - v * v
                area = m * n * (m * m - n * n)
                assert area % 84 == 0
    return 0
if __name__ == "__main__":
    print(solve())

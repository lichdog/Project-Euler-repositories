"""Problem 380: Number of spanning-tree mazes on a 100 by 500 grid, to five significant digits.
https://projecteuler.net/problem=380
Approach: A maze is a spanning tree of the grid graph.  Kirchhoff's theorem
with the known Laplacian eigenvalues of a grid gives a product over all
nonzero eigenvalue pairs; the product is summed in logarithms at high
precision and converted to scientific notation.
"""


def _log10_count(m, n):
    from mpmath import mp, mpf, cos, pi, log10

    mp.dps = 50
    # Eigenvalues are (2-2cos(pi*i/m)) + (2-2cos(pi*j/n)).
    rows = [2 - 2 * cos(pi * i / m) for i in range(m)]
    cols = [2 - 2 * cos(pi * j / n) for j in range(n)]
    total = mpf(0)
    for i, a in enumerate(rows):
        for j, b in enumerate(cols):
            if i == 0 and j == 0:
                continue
            total += log10(a + b)
    return total - log10(m * n)


def _format(m, n):
    from mpmath import mp, mpf, floor

    mp.dps = 50
    lg = _log10_count(m, n)
    exponent = int(floor(lg))
    mantissa = mpf(10) ** (lg - exponent)
    # Round to five significant digits (four decimal places).
    rounded = floor(mantissa * 10000 + mpf("0.5")) / 10000
    if rounded >= 10:
        rounded /= 10
        exponent += 1
    return f"{float(rounded):.4f}e{exponent}"


def solve():
    return _format(100, 500)


if __name__ == "__main__":
    print(solve())

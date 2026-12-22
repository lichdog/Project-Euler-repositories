"""Problem 405: Points where four tiles meet in an iterated rectangular tiling.
https://projecteuler.net/problem=405
Approach: Counting interior four-tile junctions together with the
boundary-junction counts for the long and short sides gives a linear
recurrence with characteristic roots 4, 2, 1 and -1, namely
f(n) = (2*4^n)/5 - (4*2^n)/3 + 1 - (-1)^n/15.  The required index
n = 10^(10^18) is even, and exponents are reduced modulo phi(17^7).
"""

def solve():
    mod = 17 ** 7
    phi = 16 * 17 ** 6
    # n = 10^(10^18); reduce the exponent modulo phi for bases 2 and 4.
    n_mod = pow(10, 10 ** 18, phi)
    value = (2 * pow(4, n_mod, mod) * pow(5, -1, mod)
             - 4 * pow(2, n_mod, mod) * pow(3, -1, mod)
             + 1 - pow(15, -1, mod))  # (-1)^n = 1 since n is even
    return value % mod

if __name__ == "__main__":
    print(solve())

"""Problem 335: Sum of return times for a bean-sowing process on 2^k+1 bowls.
https://projecteuler.net/problem=335
Approach: For 2^k+1 bowls the return time is 4^k-3^k+2^(k+1); sum the three geometric series modulo 7^9.
"""


def solve():
    mod = 7**9
    n = 10**18

    def geometric(r):
        return (pow(r, n + 1, mod) - 1) * pow(r - 1, -1, mod) % mod

    return (geometric(4) - geometric(3) + 2 * geometric(2)) % mod


if __name__ == "__main__":
    print(solve())

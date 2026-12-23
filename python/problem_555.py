"""Problem 555: Sum of fixed points over a family of generalised McCarthy functions.
https://projecteuler.net/problem=555
Approach: For s < k and n <= m the function returns the smallest integer at least m+1 congruent to n modulo k-s, minus s; hence fixed points form one interval of length k-s exactly when k-s divides s, and the resulting sum collapses to a divisor sum.
"""


def solve(p=10**6):
    # Put d = k-s and s = d*t.  Then k = d*(t+1) <= p, and the fixed
    # points are m+1-s .. m+k-2s (with m = p), whose sum is
    # d*(2p+1+d-2s)/2.  Writing u = t+1 and summing over u for each d
    # gives the inner formula below.
    total = 0
    for d in range(1, p // 2 + 1):
        q = p // d
        total += d * ((q - 1) * (2 * p + 1 + 3 * d) - d * (q * (q + 1) - 2)) // 2
    return total


if __name__ == "__main__":
    print(solve())

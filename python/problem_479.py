"""Problem 479: Sum over k and p of a power of the product of pairwise root sums for a cubic family.
https://projecteuler.net/problem=479
Approach: The cubic is k x^3-k^2 x^2+x-k^3, so (a+b)(b+c)(c+a)=1-k^2; sum the resulting geometric series modulo 1e9+7.
"""

MOD = 1_000_000_007


def solve(n=10**6):
    # Inverses of 1..n modulo MOD, for the geometric-series denominator -k^2.
    inv = [0] * (n + 2)
    inv[1] = 1
    for i in range(2, n + 2):
        inv[i] = MOD - (MOD // i) * inv[MOD % i] % MOD
    total = 0
    for k in range(1, n + 1):
        r = (1 - k * k) % MOD
        # sum_{p=1}^n r^p = r(r^n-1)/(r-1), and r-1 = -k^2.
        total = (total - r * (pow(r, n, MOD) - 1) % MOD * inv[k] % MOD * inv[k]) % MOD
    return total


if __name__ == "__main__":
    print(solve())

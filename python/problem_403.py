"""Problem 403: Lattice points enclosed by a parabola and a line, summed over parameters.
https://projecteuler.net/problem=403
Approach: The enclosed area is rational exactly when a^2+4b is a perfect
square d^2, and then the lattice-point count is (d^3+5d+6)/6.  Writing
s=|a| and t=(d-s)/2 turns the constraints into |t(d-t)| <= N with
|t| <= sqrt(N); for each t the inner sum over d is a polynomial prefix sum,
evaluated modulo 10^8 (via modulo 6*10^8 before dividing by 6).
"""
MOD = 10 ** 8

def _L_mod(d):
    d %= 6 * MOD
    return ((d ** 3 + 5 * d + 6) // 6) % MOD

def _prefix_L_mod(x):
    """sum_{d=0}^{x} L(d) modulo MOD, for x >= 0 (0 if x < 0)."""
    if x < 0:
        return 0
    xm = x % (12 * MOD)
    s1 = (xm * (xm + 1) // 2) % (6 * MOD)
    numerator = (s1 * s1 + 5 * s1 + 6 * (x % MOD + 1)) % (6 * MOD)
    return (numerator // 6) % MOD

def solve(n=10 ** 12):
    from math import isqrt
    # t = 0: d = s = |a| <= n, weight 2 except d = 0 (weight 1).
    total = (2 * _prefix_L_mod(n) - _L_mod(0)) % MOD
    for t in range(1, isqrt(n) + 1):
        # t > 0: s = d - 2t >= 0 and t(d-t) <= n  =>  2t <= d <= n//t + t.
        lo = 2 * t
        hi = n // t + t
        if hi >= lo:
            block = _prefix_L_mod(hi) - _prefix_L_mod(lo - 1)
            # Weight 2 for s > 0; the d = 2t term has s = 0, weight 1.
            total = (total + 2 * block - _L_mod(2 * t)) % MOD
        # t < 0 (write u = -t): s = d + 2u <= n and u(d+u) <= n
        #   => 0 <= d <= min(n - 2u, n//u - u).
        hi = min(n - 2 * t, n // t - t)
        if hi >= 0:
            total = (total + 2 * _prefix_L_mod(hi)) % MOD
    return total

if __name__ == "__main__":
    print(solve())

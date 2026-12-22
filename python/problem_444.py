"""Problem 444: The 20-fold iterated sum of expected remaining players in the roundtable lottery, at N = 10^14.
https://projecteuler.net/problem=444
Approach: Optimal play leaves H_p players in expectation for p players; the iterated sum is a polynomial in N times H_N plus a polynomial in N, whose exact rational coefficients are built from Stirling and Bernoulli numbers and evaluated in high precision.
"""
from fractions import Fraction
from mpmath import mp, mpf, log, euler

mp.dps = 80

def _stirling_first_unsigned(n):
    # Coefficients of x (x+1) ... (x+n-1).
    poly = [Fraction(1)]
    for k in range(n):
        new = [Fraction(0)] * (len(poly) + 1)
        for i, c in enumerate(poly):
            new[i] += c * k
            new[i + 1] += c
        poly = new
    return poly

def _bernoulli(n):
    bernoulli = [Fraction(1)]
    for m in range(1, n + 1):
        total = sum(Fraction(_binom(m + 1, k)) * bernoulli[k] for k in range(m))
        bernoulli.append(-total / (m + 1))
    return bernoulli

def _binom(n, k):
    if k < 0 or k > n:
        return 0
    result = 1
    for i in range(k):
        result = result * (n - i) // (i + 1)
    return result

def iterated_sum(k, n):
    """S_k(n) as (P, Q) with S_k(n) = P(n) H_n + Q(n), exact fractions.

    S_k(n) = sum_{j=1}^n C(n-j+k, k) / j, and C(n-j+k, k) is expanded as
    a polynomial in (n-j); power sums of j give the polynomial part.
    """
    # C(n-j+k, k) = (1/k!) prod_{s=1}^k ((n-j) + s)
    coeffs = _stirling_first_unsigned(k + 1)  # for prod_{s=0}^k (x+s)
    # Divide by x to get prod_{s=1}^k (x+s): drop constant term, shift.
    coeffs = coeffs[1:]
    fact = 1
    for i in range(2, k + 1):
        fact *= i
    coeffs = [c / fact for c in coeffs]  # coeffs[t] multiplies (n-j)^t
    bernoulli = _bernoulli(k)
    p_poly = [Fraction(0)] * (k + 1)  # coefficient of H_n
    q_poly = [Fraction(0)] * (k + 2)
    for t, c in enumerate(coeffs):
        # (n-j)^t / j summed over j: expand (n-j)^t.
        for u in range(t + 1):
            coef = c * _binom(t, u) * (-1) ** u  # multiplies n^(t-u) j^(u-1)
            if u == 0:
                p_poly[t] += coef
            else:
                # sum_{j=1}^n j^(u-1) = (1/u) sum_{s=0}^{u-1} C(u,s) B_s n^(u-s)
                # with B_1 = -1/2 convention handled by the +n^(u-1)/2 form:
                # use Faulhaber with Bernoulli numbers B_1 = +1/2 for sums to n.
                for s in range(u):
                    b = bernoulli[s]
                    if s == 1:
                        b = -b
                    q_poly[t - s] += coef * Fraction(_binom(u, s)) * b / u
    def evaluate(poly, x):
        return sum(mpf(c.numerator) / c.denominator * mpf(x) ** i for i, c in enumerate(poly))
    harmonic = log(n) + euler + 1 / (2 * mpf(n)) - 1 / (12 * mpf(n) ** 2) \
        + 1 / (120 * mpf(n) ** 4) - 1 / (252 * mpf(n) ** 6)
    return evaluate(p_poly, n) * harmonic + evaluate(q_poly, n)

def solve():
    value = iterated_sum(20, 10 ** 14)
    exponent = int(mp.floor(mp.log10(value)))
    mantissa = value / mpf(10) ** exponent
    return f"{float(mantissa):.9f}e{exponent}"

if __name__ == "__main__":
    print(solve())

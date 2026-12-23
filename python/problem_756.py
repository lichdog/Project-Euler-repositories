"""
Project Euler 756: Approximating a Sum
https://projecteuler.net/problem=756

Expected error of a random-sample approximation to the sum of Euler's
totient function, for n = 12345678 and sample size m = 12345.

Approach: for a fixed k, let c_k be the expected coefficient of f(k)
in the approximating sum.  Summing the gap distribution over the
possible previous sample point and simplifying the binomial sums
gives the closed form

    1 - c_k = ((n-k-m+1)/m) * C(n-k, m-1) / C(n, m).

Hence, with w_k = 1 - c_k, w_1 = (n-m)/n and
w_{k+1} / w_k = (n-k-m) / (n-k), and the expected error is
sum_k phi(k) w_k.  The weights decay superexponentially in the
relevant range: w_200000 is below 10^-87 and the ratio thereafter is
below 0.999, so truncating the sum at k = 200000 changes it by far
less than 10^-70.  Totients up to that point are sieved and the sum
is accumulated in long double precision.  The same formula gives
5842.849907... for the totient example in the statement.

Answer: 607238.610661
"""

import numpy as np

TRUNCATION = 200_000


def expected_error(n: int, m: int) -> np.longdouble:
    limit = min(TRUNCATION, n - m)
    # Sieve for Euler's totient up to limit.
    phi = np.arange(limit + 1, dtype=np.int64)
    is_composite = np.zeros(limit + 1, dtype=bool)
    for p in range(2, limit + 1):
        if not is_composite[p]:
            if p * p <= limit:
                is_composite[p * p :: p] = True
            phi[p::p] -= phi[p::p] // p

    k = np.arange(1, limit + 1, dtype=np.longdouble)
    ratios = (n - k - m) / (n - k)
    w = np.empty_like(k)
    w[0] = np.longdouble(n - m) / np.longdouble(n)
    if limit > 1:
        w[1:] = w[0] * np.cumprod(ratios[:-1])
    return np.sum(phi[1:].astype(np.longdouble) * w)


def solve() -> str:
    value = expected_error(12345678, 12345)
    answer = f"{value:.6f}"
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

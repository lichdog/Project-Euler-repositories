"""First n > 42 for which the number of palindromic compositions of n containing a 2 is a multiple of a million.

https://projecteuler.net/problem=710

There are 2^floor(n/2) palindromic compositions of n.  Let a(n) count
those with no part equal to 2.  A palindromic composition is a left half
(any composition with parts != 2), an optional central part != 2, and
the mirror image; simplifying the resulting generating function gives
sum a(n) x^n = 1 / (1 - x^2 - x^3), i.e. a(n) = a(n-2) + a(n-3) with
a(0) = a(1) = a(2) = 1.  Hence t(n) = 2^floor(n/2) - a(n), and we scan
n increasing, keeping everything modulo 10^6.

Answer: 1275000
"""

MOD = 10**6


def t_exact(n):
    a = [0] * (n + 1)
    a[0] = 1
    if n >= 1:
        a[1] = 1
    if n >= 2:
        a[2] = 1
    for i in range(3, n + 1):
        a[i] = a[i - 2] + a[i - 3]
    return 2 ** (n // 2) - a[n]


def solve():
    assert t_exact(6) == 4
    assert t_exact(20) == 824
    assert t_exact(42) == 1999923
    # a(n) modulo MOD with a rolling window; pow2 = 2^floor(n/2) mod MOD.
    a_nm3, a_nm2, a_nm1 = 1, 1, 1  # a(0), a(1), a(2)
    pow2 = 2  # n = 3: 2^1
    n = 3
    while True:
        a_n = (a_nm2 + a_nm3) % MOD
        if n > 42 and (pow2 - a_n) % MOD == 0:
            return n
        a_nm3, a_nm2, a_nm1 = a_nm2, a_nm1, a_n
        n += 1
        if n % 2 == 0:
            pow2 = (pow2 * 2) % MOD


if __name__ == "__main__":
    print(solve())

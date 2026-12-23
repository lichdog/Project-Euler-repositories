"""Project Euler 809: a rational recurrence that produces a power tower.
https://projecteuler.net/problem=809

Approach: writing L_k(m) = f(m + 1/k), the recurrence gives
L_k(m) = L_{k-1}(L_k(m - 1)) for k > 2, with L_2(m) = m + 2.  Hence
L_5 values are towers of 2 minus 3, and L_7(3) (the target, since
22/7 = 3 + 1/7) is a tower of 2 of enormous height minus 3.  A tower of
height 100 already stabilises modulo 10^15; it is evaluated by the usual
totient recursion with the exponent lifted by phi once it is large.

Answer: 75353432948733
"""


def _phi(n):
    result = n
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            while x % d == 0:
                x //= d
            result -= result // d
        d += 1 if d == 2 else 2
    if x > 1:
        result -= result // x
    return result


def _tower(height, mod):
    if mod == 1:
        return 0
    if height == 1:
        return 2 % mod
    ph = _phi(mod)
    exp = _tower(height - 1, ph)
    if height - 1 >= 5:
        exp += ph
    return pow(2, exp, mod)


def solve():
    ans = (_tower(100, 10**15) - 3) % 10**15
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

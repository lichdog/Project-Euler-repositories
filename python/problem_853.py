"""Project Euler 853: Pisano Periods 1.
https://projecteuler.net/problem=853

Summary: sum n<10^9 whose Fibonacci period modulo n is exactly 120.
Approach: pi(n) divides 120 iff F_120=0 and F_121=1 modulo n, i.e. n divides
gcd(F_120, F_121-1).  Writing 120=2m with m even, the identities
F_2m=F_m*L_m and F_(2m+1)-1=F_m*L_(m+1) (m even) show that gcd is F_60.
Enumerate its divisors below 10^9 and test which divisors of 120 are periods.
Answer: 44511058204
"""


def fib_pair(n, mod=None):
    if n == 0:
        return (0, 1)
    a, b = fib_pair(n >> 1, mod)
    c = a * (2 * b - a)
    d = a * a + b * b
    if mod:
        c %= mod
        d %= mod
    return (d, c + d) if n & 1 else (c, d)


def period_divides(d, n):
    if n == 1:
        return True
    a, b = fib_pair(d, n)
    return a == 0 and b == 1


def solve():
    f60 = fib_pair(60)[0]
    # Factor F_60 by trial division (its prime factors are small).
    x, fac, d = f60, {}, 2
    while d * d <= x:
        while x % d == 0:
            fac[d] = fac.get(d, 0) + 1
            x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        fac[x] = fac.get(x, 0) + 1
    divisors = [1]
    for p, e in fac.items():
        divisors = [v * p ** i for v in divisors for i in range(e + 1)]
    divs120 = [d for d in range(1, 121) if 120 % d == 0]
    ans = 0
    for n in divisors:
        if n >= 10 ** 9:
            continue
        period = next(d for d in divs120 if period_divides(d, n))
        if period == 120:
            ans += n
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Problem 682: 5-Smooth Pairs.
https://projecteuler.net/problem=682
Approach: A 5-smooth number 2^a 3^b 5^c has s = 2a+3b+5c and
Omega = a+b+c. Extracting the diagonal Omega(p)=Omega(q) from the bivariate
generating function (a roots-of-unity filter in the Omega variable) gives a
rational generating function for f(n) whose denominator yields a linear
recurrence of order 32. The first 32 values come from brute force over
exponent triples, the recurrence is checked against brute force up to 100,
and f(10^7) is evaluated by linear-recurrence exponentiation (Kitamasa).
"""

MOD = 1_000_000_007
# f(n) = sum_d COEFF[d] * f(n-d) for n > 12.
COEFF = {
    1: 1, 6: 1, 9: -1, 10: 1, 11: -1, 13: -1, 19: 1, 21: 1,
    22: -1, 23: 1, 26: -1, 31: -1, 32: 1,
}
ORDER = 32


def brute_values(limit):
    points = []
    a = 0
    while 2 * a <= limit:
        b = 0
        while 2 * a + 3 * b <= limit:
            c = 0
            while 2 * a + 3 * b + 5 * c <= limit:
                points.append((a + b + c, 2 * a + 3 * b + 5 * c))
                c += 1
            b += 1
        a += 1
    values = [0] * (limit + 1)
    for omega1, s1 in points:
        for omega2, s2 in points:
            if omega1 == omega2 and s1 + s2 <= limit:
                values[s1 + s2] += 1
    return values


def linear_recurrence(n, init):
    """nth term (0-indexed) of the recurrence, modulo MOD, given init[0..31]."""
    if n < len(init):
        return init[n] % MOD

    def combine(p, q):
        res = [0] * (2 * ORDER)
        for i, pi in enumerate(p):
            if pi:
                for j, qj in enumerate(q):
                    res[i + j] = (res[i + j] + pi * qj) % MOD
        for i in range(2 * ORDER - 1, ORDER - 1, -1):
            if res[i]:
                coef = res[i]
                for d, c in COEFF.items():
                    res[i - d] = (res[i - d] + coef * c) % MOD
        return res[:ORDER]

    result = [0] * ORDER
    result[0] = 1
    base = [0] * ORDER
    base[1] = 1
    e = n
    while e:
        if e & 1:
            result = combine(result, base)
        base = combine(base, base)
        e >>= 1
    return sum(result[i] * init[i] for i in range(ORDER)) % MOD


def solve():
    init = brute_values(100)
    # Sanity: the recurrence must reproduce brute force up to 100.
    check = init[:ORDER] + [0] * (101 - ORDER)
    for n in range(ORDER, 101):
        check[n] = sum(c * check[n - d] for d, c in COEFF.items())
    assert check == init
    return linear_recurrence(10**7, [v % MOD for v in init[:ORDER]])


if __name__ == "__main__":
    print(solve())

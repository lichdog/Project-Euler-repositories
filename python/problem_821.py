"""Project Euler 821: largest covered part of [1, n] by a 123-separable set.
https://projecteuler.net/problem=821

Approach: split integers by their part coprime to 6; in each component
{m 2^a 3^b} choosing a base covers the tromino {(a,b), (a+1,b), (a,b+1)}
and trominoes must be disjoint.  For a component bounded by L the optimum
is |{2^a 3^b <= L}| minus the number of exceptional values
E = {6, 24, 54} union {384*8^t} union {243*27^t} not exceeding L
(verified by integer programming for L up to 10^16, where the deficit is
exactly the exceptional count).  Summing over components and swapping
the order of summation gives F(N) as a short sum over smooth s and
exceptional e of C(floor(N/s)) resp. C(floor(N/e)), where C(x) counts
integers <= x coprime to 6.

Answer: 9219661511328178
"""


def _coprime6(x):
    return x - x // 2 - x // 3 + x // 6


def solve(n=10**16):
    smooth = []
    a = 1
    while a <= n:
        b = a
        while b <= n:
            smooth.append(b)
            if b > n // 3:
                break
            b *= 3
        if a > n // 2:
            break
        a *= 2
    exceptional = [6, 24, 54]
    x = 384
    while x <= n:
        exceptional.append(x)
        x *= 8
    x = 243
    while x <= n:
        exceptional.append(x)
        x *= 27
    ans = sum(_coprime6(n // s) for s in smooth) - sum(
        _coprime6(n // e) for e in exceptional if e <= n
    )
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

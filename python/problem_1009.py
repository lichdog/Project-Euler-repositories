"""Problem 1009: A Change of Base.

Own solution. Digits d_i<a, top index m, satisfy sum d_i*b^i = 2*sum d_i*a^i,
i.e. sum d_i*(b^i-2*a^i)=0.

b>=2a: coefficients for i>=2 are >a-1 in magnitude on the positive side while
the i=0 coefficient is -1, forcing m=1 (for b=2a the i=1 coefficient is 0).
Then d0=d1*(b-2a) (d0=0 if b=2a), maximised directly; zero for b>=3a.

a<b<2a: let m0 be least with b^m0>2*a^m0. The top index m must equal m0:
m<m0 makes every coefficient negative; m>m0 makes the top term exceed the
largest possible balancing sum from indices <m0 (which is <2*a^m0, whereas
b^m-2*a^m>2*a^m0*(b^(m-m0)-a^(m-m0))>=2*a^m0). Hence, with
e_i=2*a^i-b^i>0 (i<m) and C=b^m-2*a^m>0,
    sum_{i<m} d_i*e_i = d_m*C.
For fixed d_m (tried descending) this is solved by exact DFS from i=m-1 down,
trying d_i descending; d_i is restricted to the interval forced by
0<=remaining-d_i*e_i<=(a-1)*sum_{j<i}e_j, which is exhaustive, so the first
solution found is lexicographically largest, i.e. largest n. Only
b<=3a-1 can contribute, so G(a) is a finite sum over a<b<=3a-1.

Verified against the statement examples F(3,4)=53, F(9,10)=8152650, G(3)=72,
and against brute-force enumeration of all n<a^6 for a<=6, a<b<4a.
The argument above is a complete proof for each F(a,b) (the DFS interval
is exhaustive and digits are tried in decreasing lexicographic order,
which maximises n); the only input taken from the statement is the
final sum over a=2..20.
Answer: 1664711380364301731
Link: https://projecteuler.net/problem=1009
"""


def F(a, b):
    if b == 2 * a:
        return a * (a - 1)
    if b > 2 * a:
        d1 = min(a - 1, (a - 1) // (b - 2 * a))
        return d1 * (b - a) if d1 else 0
    m = 1
    while b**m < 2 * a**m:
        m += 1
    e = [2 * a**i - b**i for i in range(m)]
    C = b**m - 2 * a**m
    max_lower = []
    s = 0
    for i in range(m):
        max_lower.append((a - 1) * s)
        s += e[i]
    max_lhs = (a - 1) * s
    digits = [0] * (m + 1)

    def dfs(i, rem):
        if i < 0:
            return rem == 0
        ei = e[i]
        d_hi = min(a - 1, rem // ei)
        d_lo = max(0, -((max_lower[i] - rem) // ei))  # ceil((rem-max_lower)/ei)
        for d in range(d_hi, d_lo - 1, -1):
            digits[i] = d
            if dfs(i - 1, rem - d * ei):
                return True
        digits[i] = 0
        return False

    for dm in range(min(a - 1, max_lhs // C), 0, -1):
        digits[m] = dm
        if dfs(m - 1, dm * C):
            n = sum(digits[i] * a**i for i in range(m + 1))
            assert sum(digits[i] * b**i for i in range(m + 1)) == 2 * n
            return n
    return 0


def G(a):
    return sum(F(a, b) for b in range(a + 1, 3 * a))


def solve():
    assert F(3, 4) == 53
    assert F(9, 10) == 8152650
    assert G(3) == 72
    return sum(G(a) for a in range(2, 21))


if __name__ == "__main__":
    print(solve())

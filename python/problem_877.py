"""XOR-product quadratic equation; XOR of the larger roots up to 10^18.

https://projecteuler.net/problem=877

Approach: work in GF(2)[x], where the XOR-product is polynomial
multiplication.  For a solution (a, b) with b > 3 one has
deg b = deg a + 1 (otherwise the highest-degree term of
a^2 + x*a*b + b^2 cannot cancel down to the constant 5), and the
other root in b is b xor (a << 1), of smaller degree.  Hence every
solution descends by repeatedly replacing (a, b) with that other
root, and the descent can only stop at a = 0, which forces b = 3
(since b^2 = 5 = 101_2).  So all solutions form the single chain
u_0 = 0, u_1 = 3, u_{n+1} = (u_n << 1) xor u_{n-1}, with
consecutive terms as the solutions.  XOR the terms u_n (n >= 1)
that do not exceed 10^18.  (Check: up to 10 this gives 3 xor 6 = 5.)

Answer: 336785000760344621
"""


def xmul(x, y):
    r = 0
    while y:
        if y & 1:
            r ^= x
        x <<= 1
        y >>= 1
    return r


def solve(limit=10**18):
    prev, cur = 0, 3
    ans = 0
    while cur <= limit:
        # sanity: consecutive terms really satisfy the equation
        assert xmul(prev, prev) ^ (xmul(prev, cur) << 1) ^ xmul(cur, cur) == 5
        ans ^= cur
        prev, cur = cur, (cur << 1) ^ prev
    return ans


if __name__ == "__main__":
    print(solve())

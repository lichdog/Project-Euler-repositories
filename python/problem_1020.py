"""Problem 1020: Sum of F_{k+s(k)} for k up to 10^18 modulo 10^9+7.
Approach: For a block of 2^m consecutive k with the same higher bits, only
the two sums of F_{k+s(k)} and F_{k+s(k)+1} over the block are needed,
because shifting the Fibonacci index by any constant is a linear map given
by fast doubling.  Block summaries are built by combining halves (the upper
half has popcount one larger), and the range [0,N] is decomposed by bits.
This reproduces S(10)=369 and S(50) modulo 10^9+7.
Answer: 84327162
Link: https://projecteuler.net/problem=1020
"""

MOD = 10**9 + 7


def fib_pair(n):
    if n == 0:
        return (0, 1)
    a, b = fib_pair(n >> 1)
    c = a * ((2 * b - a) % MOD) % MOD
    d = (a * a + b * b) % MOD
    return (d, (c + d) % MOD) if n & 1 else (c, d)


def shift(u, v, c):
    """Given sums of F_x and F_{x+1}, return sums of F_{x+c} and F_{x+c+1}."""
    if c == 0:
        return u, v
    fc, fc1 = fib_pair(c)
    fcm1 = (fc1 - fc) % MOD
    return (fc * v + fcm1 * u) % MOD, (fc1 * v + fc * u) % MOD


def S(N):
    blocks = [(0, 1)]  # m=0: k=0, F_0=0, F_1=1
    for m in range(1, 61):
        u, v = blocks[-1]
        u2, v2 = shift(u, v, (1 << (m - 1)) + 1)
        blocks.append(((u + u2) % MOD, (v + v2) % MOD))
    total = 0
    offset = 0
    pop = 0
    for m in range(N.bit_length() - 1, -1, -1):
        if (N >> m) & 1:
            u, v = blocks[m]
            uc, _ = shift(u, v, offset + pop)
            total = (total + uc) % MOD
            offset += 1 << m
            pop += 1
    total = (total + fib_pair(N + bin(N).count("1"))[0]) % MOD
    return total


def solve():
    return S(10**18)


if __name__ == "__main__":
    assert S(10) == 369
    assert S(50) == 161052232733 % MOD
    print(solve())

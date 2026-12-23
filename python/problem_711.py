"""Sum of starting values for which the second player wins the binary blackboard game.

https://projecteuler.net/problem=711

Only the parity of the total number of written 1 bits matters.  Call a
position with remaining budget r and current parity p losing (for the
player who wants odd parity, to move) if optimal play makes the final
parity even.  A short induction on r shows the losing positions are
exactly r = 0 and the values n below with popcount(n) = p (mod 2),
where the exceptional values are: 4^(k+1) - 1 for each k >= 0, and in
each block [4^k, 2*4^k) the values 4^k + b for b in a set B_k defined
by B_0 = {0} and
    B_{k+1} = B_k  union  (4^k + (B_k \\ {4^k - 1}))  union  {4^(k+1) - 1}.
Thus |B_k| = 2^k, and writing T_k for the sum of B_k gives
T_{k+1} = 2 T_k + (2^k + 2) 4^k, whence
T_k = 2^(k-1) (4^k - 1) / 3 + 4^k - 2^k.
For N = 2K the required sum over n <= 2^N is
    sum_{k<K} [ (8^k + T_k) + (4^(k+1) - 1) ] + 4^K,
a combination of geometric series, evaluated modulo 1,000,000,007.

Answer: 541510990
"""

MOD = 1_000_000_007


def geom(ratio, terms):
    """Sum_{k=0}^{terms-1} ratio^k modulo MOD."""
    if terms == 0:
        return 0
    return (pow(ratio, terms, MOD) - 1) * pow(ratio - 1, MOD - 2, MOD) % MOD


def S(N):
    """Sum of exceptional n <= 2^N, modulo MOD.  N must be even."""
    assert N % 2 == 0
    K = N // 2
    # Sum over k = 0..K-1 of 8^k + T_k + 4^(k+1) - 1, plus 4^K.
    # T_k = (8^k - 2^k)/6 + 4^k - 2^k.
    sum_8 = geom(8, K)
    sum_4 = geom(4, K)
    sum_2 = geom(2, K)
    inv6 = pow(6, MOD - 2, MOD)
    sum_T = ((sum_8 - sum_2) * inv6 + sum_4 - sum_2) % MOD
    total = sum_8 + sum_T + 4 * sum_4 - K + pow(4, K, MOD)
    return total % MOD


def solve():
    assert S(4) == 46
    assert S(12) == 54532
    assert S(1234) == 690421393
    return S(12345678)


if __name__ == "__main__":
    print(solve())

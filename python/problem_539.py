"""Problem 539: Sum of last survivors under alternating odd elimination, up to 10^18, modulo 987654321.
https://projecteuler.net/problem=539
Approach: Track the survivor offset for a pass starting from the left and from the right; each pass halves the list, giving coupled recurrences for the two offsets and their prefix sums.
"""
MOD = 987_654_321


def _rec(n):
    """Return (A, B, ql, qr): prefix sums (mod MOD) and survivor offsets.

    ql/qr are the 0-based survivor positions in a list of length n when the
    first pass runs left-to-right / right-to-left; A and B are the sums of
    ql and qr over all lengths 1..n.
    """
    if n == 1:
        return 0, 0, 0, 0
    m = n // 2
    a_m, b_m, ql_m, qr_m = _rec(m)
    ql = 1 + 2 * qr_m
    qr = (n & 1) + 2 * ql_m
    # Sum over lengths 2..n of the halved-length offsets: each m' < m occurs
    # twice, and m itself once if n is even, twice if n is odd.
    sum_qr = 2 * b_m - (qr_m if n % 2 == 0 else 0)
    sum_ql = 2 * a_m - (ql_m if n % 2 == 0 else 0)
    a = (n - 1) + 2 * sum_qr
    b = (n - 1) // 2 + 2 * sum_ql
    return a % MOD, b % MOD, ql, qr


def P(n):
    return 1 + _rec(n)[2]


def S(n):
    return (n + _rec(n)[0]) % MOD


def solve():
    return S(10**18)


if __name__ == "__main__":
    print(solve())

"""Problem 356: Last eight digits of a sum of floors of huge powers of cubic roots.
https://projecteuler.net/problem=356
Approach: Power sums of all three roots obey a linear recurrence and are
integers; the two small roots contribute a positive amount below 1 to the
power sum, so each floor is the power sum minus 1.  Matrix exponentiation
modulo 10^8 evaluates the recurrences.
"""
MOD = 10 ** 8
EXP = 987654321


def _mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) % MOD for j in range(3)]
            for i in range(3)]


def _power_sum(n, k):
    # s_j = sum of j-th powers of the roots of x^3 - 2^n x^2 + n.
    # s_0 = 3, s_1 = 2^n, s_2 = 2^(2n); s_j = 2^n s_{j-1} - n s_{j-3}.
    if k == 0:
        return 3
    if k == 1:
        return pow(2, n, MOD)
    if k == 2:
        return pow(2, 2 * n, MOD)
    a = pow(2, n, MOD)
    mat = [[a, 0, (-n) % MOD], [1, 0, 0], [0, 1, 0]]
    # Raise mat to k-2 and apply to (s_2, s_1, s_0).
    result = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    e = k - 2
    base = mat
    while e:
        if e & 1:
            result = _mat_mul(base, result)
        base = _mat_mul(base, base)
        e >>= 1
    vec = [pow(2, 2 * n, MOD), a, 3]
    return sum(result[0][j] * vec[j] for j in range(3)) % MOD


def solve():
    total = 0
    for n in range(1, 31):
        total = (total + _power_sum(n, EXP) - 1) % MOD
    return f"{total:08d}"


if __name__ == "__main__":
    print(solve())

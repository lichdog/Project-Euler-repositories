"""Problem 382: Last nine digits of the number of polygon-generating subsets of the first 10^18 terms of s_n = s_{n-1} + s_{n-3}.
https://projecteuler.net/problem=382
Approach: A subset fails exactly when it is empty or its largest element is
at least the sum of the rest.  If A_m counts subsets of the first m-1 terms
with sum at most s_m, the answer is 2^n - 1 - sum A_m.  The A_m satisfy
the order-eight recurrence below (its characteristic polynomial factors as
(x-2)(x-1)(x^3-x-1)(x^3+x-1)); it is evaluated at n=10^18 by linear
recurrence exponentiation modulo 10^9.
"""
MOD = 10 ** 9
COEFF = [3, -2, 2, -5, 1, 1, 3, -2]  # A_m = sum COEFF[j] * A_{m-1-j}
INITIAL = [1, 2, 4, 6, 11, 20, 36, 67]  # A_1 .. A_8, by direct enumeration


def _advance(n):
    """Return sum_{m=1}^n A_m mod MOD by exponentiating the 9x9
    companion matrix for (A_m, ..., A_{m-7}, partial sum)."""
    if n <= len(INITIAL):
        return sum(INITIAL[:n]) % MOD
    d = len(COEFF)
    size = d + 1
    # State: [A_m, A_{m-1}, ..., A_{m-7}, S_m], S_m = sum_{i<=m} A_i.
    # Transition to m+1.
    mat = [[0] * size for _ in range(size)]
    for j in range(d):
        mat[0][j] = COEFF[j] % MOD
        mat[d][j] = COEFF[j] % MOD
    for i in range(1, d):
        mat[i][i - 1] = 1
    mat[d][d] = 1

    def mul(a, b):
        out = [[0] * size for _ in range(size)]
        for i in range(size):
            ai = a[i]
            oi = out[i]
            for k in range(size):
                if ai[k]:
                    aik = ai[k]
                    bk = b[k]
                    for j in range(size):
                        oi[j] = (oi[j] + aik * bk[j]) % MOD
        return out

    def mul_vec(a, v):
        return [sum(a[i][j] * v[j] for j in range(size)) % MOD for i in range(size)]

    state = [INITIAL[7 - i] for i in range(d)] + [sum(INITIAL) % MOD]
    steps = n - 8
    while steps:
        if steps & 1:
            state = mul_vec(mat, state)
        steps >>= 1
        if steps:
            mat = mul(mat, mat)
    return state[d]


def _f(n):
    return (pow(2, n, MOD) - 1 - _advance(n)) % MOD


def solve():
    return str(_f(10 ** 18)).zfill(9)


if __name__ == "__main__":
    print(solve())

"""Problem 377: Sum, over i=1..17, of the total of all zero-free integers whose digit sum is 13^i, last nine digits.
https://projecteuler.net/problem=377
Approach: Let c(n) count such integers with digit sum n and f(n) be their total.
Appending a digit gives coupled order-9 recurrences for c and f; the resulting
18-dimensional linear transition is exponentiated modulo 10^9 for each 13^i.
"""
MOD = 10 ** 9
DIM = 18


def _mat_mul(a, b):
    # Entries are below MOD; split into 15-bit chunks so int64 cannot overflow.
    import numpy as np

    a0, a1 = a & 32767, a >> 15
    b0, b1 = b & 32767, b >> 15
    out = (
        a0 @ b0
        + ((a0 @ b1 + a1 @ b0) << 15)
        + ((a1 @ b1) << 30)
    ) % MOD
    return out.astype("int64")


def _transition():
    import numpy as np

    m = np.zeros((DIM, DIM), dtype="int64")
    # State: f(n),...,f(n-8), c(n),...,c(n-8).  Build f(n+1), c(n+1).
    for d in range(1, 10):
        # Term involving f(n+1-d): in the state this is f(n-(d-1)).
        m[0, d - 1] = 10
        m[0, 9 + d - 1] = d
        m[9, 9 + d - 1] = 1
    for i in range(8):
        m[1 + i, i] = 1
        m[10 + i, 9 + i] = 1
    return m


def _f(n):
    """f(n) modulo 10^9, for n >= 0 (with f(0)=0)."""
    import numpy as np

    if n == 0:
        return 0
    # State at 0: f(0)=f(-1)=...=0, c(0)=1, c(-1)=...=0.
    state = np.zeros(DIM, dtype="int64")
    state[9] = 1
    mat = _transition()
    power = n
    while power:
        if power & 1:
            state = _mat_mul(mat, state.reshape(DIM, 1)).ravel()
        power >>= 1
        if power:
            mat = _mat_mul(mat, mat)
    return int(state[0])


def solve():
    return str(sum(_f(13 ** i) for i in range(1, 18)) % MOD).zfill(9)


if __name__ == "__main__":
    print(solve())

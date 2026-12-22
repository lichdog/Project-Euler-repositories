"""Problem 400: Last 18 digits of the number of winning first moves on the Fibonacci tree T(10000).
https://projecteuler.net/problem=400
Approach: A child subtree is a component in which a move deletes the whole
component or prunes inside it.  If h(T) is its Grundy number and x(T) the
xor of h over T's children, then h(T) = x(T) + 1: pruning one child can
achieve every xor value below x(T) (a Nim move in that child) and never
x(T) itself.  Hence h_k = (h_{k-1} xor h_{k-2}) + 1 for Fibonacci trees.
Counting, for each k, the component moves achieving each Grundy value
gives a recurrence over value vectors; a first move wins exactly when it
leaves xor 0.  Counts are kept modulo 10^18.
"""
import numpy as np

MOD = 10 ** 18


def _f(k_max):
    h = [0] * (k_max + 1)
    if k_max >= 1:
        h[1] = 1
    for k in range(2, k_max + 1):
        h[k] = (h[k - 1] ^ h[k - 2]) + 1
    # c_prev2 = move counts for T(k-2), c_prev for T(k-1); entry b counts
    # component moves after which the component Grundy number is b.
    # The length exceeds every h_k for k <= 10000 and is a power of two,
    # so xor indices below it stay in range.
    size = 16384
    c_prev2 = np.zeros(size, dtype=np.int64)  # T(0): no moves
    c_prev = np.zeros(size, dtype=np.int64)
    if k_max >= 1:
        c_prev[0] = 1  # T(1): delete the single node
    f = 0
    idx = np.arange(size - 1)
    for k in range(2, k_max + 1):
        f = int((int(c_prev[h[k - 2]]) + int(c_prev2[h[k - 1]])) % MOD)
        ck = np.zeros(size, dtype=np.int64)
        ck[0] = 1  # delete the root of the component
        # Prune in the left or right child: resulting Grundy value is
        # ((child option value) xor (other child's h)) + 1.
        # Entries are below MOD, so their sum fits in int64.
        ck[1:] = (c_prev[idx ^ h[k - 2]] + c_prev2[idx ^ h[k - 1]]) % MOD
        c_prev2, c_prev = c_prev, ck
    return f


def solve():
    return str(_f(10000)).zfill(18)


if __name__ == "__main__":
    print(solve())

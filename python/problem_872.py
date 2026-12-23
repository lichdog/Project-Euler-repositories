"""Project Euler 872: Recursive Tree.
https://projecteuler.net/problem=872

Summary: sum of ancestors of 9^17 in the recursively built tree T_(10^17).
Approach: induction on the construction shows the parent of k in T_n is
k plus the largest power of two not exceeding n-k: at birth node t adopts
exactly t-1, t-2, t-4, ... (the largest-child path), and a node is readopted
exactly when a later birth difference is a power of two.  Iterating this
parent rule clears the highest set bit of the gap each step; it reproduces
f(6,1)=12 and f(10,3)=29.
Answer: 2903144925319290239
"""


def f(n, k):
    total = k
    x = k
    while x < n:
        gap = n - x
        x += 1 << (gap.bit_length() - 1)
        total += x
    return total


def solve():
    assert f(6, 1) == 12
    assert f(10, 3) == 29
    ans = f(10 ** 17, 9 ** 17)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

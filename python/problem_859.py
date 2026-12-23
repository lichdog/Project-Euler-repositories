"""Project Euler 859: Cookie Game.
https://projecteuler.net/problem=859

Summary: count partitions of 300 cookies from which Even (second player) wins.
Approach: a pile is a partizan component with Odd as Left.  Its value a_n is
an integer: a_0=0, a_(2m+1)={2a_m|} and a_(2m)={|2a_(m-1)}, and {x|}=x+1
for x>=0, 0 for x<0 (dually for {|x}).  A sum of piles is therefore worth
sum a_(pile), and Even wins exactly when this is <=0.  Counting partitions
of 300 by the sum of a-values is a coin-change DP (numpy); it reproduces
C(5)=2 and C(16)=64.
Answer: 1527162658488196
"""

import numpy as np


def pile_values(limit):
    a = [0] * (limit + 1)
    for n in range(1, limit + 1):
        if n % 2 == 1:
            v = 2 * a[(n - 1) // 2]
            a[n] = v + 1 if v >= 0 else 0
        else:
            v = 2 * a[n // 2 - 1]
            a[n] = v - 1 if v <= 0 else 0
    return a


def count_even_wins(n):
    a = pile_values(n)
    offset = 400
    width = 801
    dp = np.zeros((n + 1, width), dtype=np.int64)
    dp[0, offset] = 1
    for part in range(1, n + 1):
        shift = a[part]
        for total in range(part, n + 1):
            if shift >= 0:
                dp[total, shift:] += dp[total - part, :width - shift]
            else:
                dp[total, :width + shift] += dp[total - part, -shift:]
    return int(dp[n, :offset + 1].sum())


def solve():
    assert count_even_wins(5) == 2
    assert count_even_wins(16) == 64
    ans = count_even_wins(300)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

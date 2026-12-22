"""Problem 488: Sum of heap sizes over losing positions of a three-heap Nim variant with distinct heap sizes.
https://projecteuler.net/problem=488
Approach: With x=a+1 etc. the losing positions are exactly x<y<z with x xor y xor z=0; count and sum them with a bit DP, then remove the x=1 cases.
"""


def F(N):
    # dp[lt1][lt2][tight] = [count, sum of x+y+z]
    dp = [[[ [0, 0] for _ in range(2)] for _ in range(2)] for _ in range(2)]
    dp[0][0][1] = [1, 0]
    patterns = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    for bit in range(N.bit_length() - 1, -1, -1):
        nbit = (N >> bit) & 1
        ndp = [[[ [0, 0] for _ in range(2)] for _ in range(2)] for _ in range(2)]
        for lt1 in range(2):
            for lt2 in range(2):
                for tight in range(2):
                    cnt, sm = dp[lt1][lt2][tight]
                    if cnt == 0:
                        continue
                    for xb, yb, zb in patterns:
                        if not lt1 and xb > yb:
                            continue
                        if not lt2 and yb > zb:
                            continue
                        if tight and zb > nbit:
                            continue
                        nlt1 = lt1 or xb < yb
                        nlt2 = lt2 or yb < zb
                        ntight = tight and zb == nbit
                        cell = ndp[nlt1][nlt2][ntight]
                        cell[0] += cnt
                        cell[1] += sm + cnt * ((xb + yb + zb) << bit)
        dp = ndp
    total = 0
    for tight in range(2):
        cnt, sm = dp[1][1][tight]
        total += sm - 3 * cnt
    # Subtract x=1 cases: y even, z=y+1, 2<=y<=N-1.  Their contribution is 2y-1.
    # (x=0 gives y=z, impossible under x<y<z.)
    if N >= 3:
        ymax = N - 1
        if ymax % 2:
            ymax -= 1
        if ymax >= 2:
            k = ymax // 2  # y = 2,4,...,2k
            total -= sum(4 * i - 1 for i in range(1, k + 1)) if k < 10 else (2 * k * (k + 1) - k)
    return total


def solve():
    return f"{F(10**18) % 10**9:09d}"


if __name__ == "__main__":
    print(solve())

"""Problem 612: Pairs below 10^18 sharing a decimal digit, modulo
1000267129.
https://projecteuler.net/problem=612
Approach: Count numbers by their set of decimal digits (a 10-bit mask)
with a digit DP, subtract the pairs whose masks are disjoint (summed over
submasks of complements) from the total number of pairs.
"""
MOD = 1_000_267_129


def friend_pairs(n):
    """f(n): pairs 1 <= p < q < n sharing a decimal digit."""
    digits = list(map(int, str(n - 1)))
    # dp[mask][started][tight]
    dp = [[[0, 0], [0, 0]] for _ in range(1 << 10)]
    dp[0][0][1] = 1
    for limit in digits:
        ndp = [[[0, 0], [0, 0]] for _ in range(1 << 10)]
        for mask in range(1 << 10):
            for started in (0, 1):
                for tight in (0, 1):
                    ways = dp[mask][started][tight]
                    if not ways:
                        continue
                    top = limit if tight else 9
                    for d in range(top + 1):
                        ntight = 1 if tight and d == limit else 0
                        if not started and d == 0:
                            ndp[0][0][ntight] += ways
                        else:
                            ndp[mask | (1 << d)][1][ntight] += ways
        dp = ndp
    count = [dp[mask][1][0] + dp[mask][1][1] for mask in range(1 << 10)]

    disjoint_ordered = 0
    full = (1 << 10) - 1
    for mask in range(1 << 10):
        if not count[mask]:
            continue
        complement = full ^ mask
        sub = complement
        while True:
            disjoint_ordered += count[mask] * count[sub]
            if sub == 0:
                break
            sub = (sub - 1) & complement
    total_pairs = (n - 1) * (n - 2) // 2
    return total_pairs - disjoint_ordered // 2


def solve():
    return friend_pairs(10**18) % MOD


if __name__ == "__main__":
    print(solve())

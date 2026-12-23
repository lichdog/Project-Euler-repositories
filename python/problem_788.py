"""Counting dominating numbers.

https://projecteuler.net/problem=788

Approach: count by number of digits L and by the dominating digit d, which
occurs m > L/2 times (so d is unique).  For d != 0, split on whether the
leading digit is d; for d = 0 the zeros lie in the last L-1 positions.
Binomial coefficients modulo 1,000,000,007 come from factorials.

Answer: 471745499
"""

MOD = 1_000_000_007


def D(N: int, mod: int = MOD) -> int:
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % mod
    inv_fact = [1] * (N + 1)
    inv_fact[N] = pow(fact[N], mod - 2, mod)
    for i in range(N, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % mod

    def C(n: int, k: int) -> int:
        if k < 0 or k > n:
            return 0
        return fact[n] * inv_fact[k] % mod * inv_fact[n - k] % mod

    pow9 = [1] * (N + 1)
    for i in range(1, N + 1):
        pow9[i] = pow9[i - 1] * 9 % mod

    total = 0
    for L in range(1, N + 1):
        for m in range(L // 2 + 1, L + 1):
            rest = L - m
            # dominating digit d != 0 (9 choices)
            first_is_d = C(L - 1, m - 1) * pow9[rest] % mod
            first_not_d = 0
            if rest >= 1:
                first_not_d = C(L - 1, m) * 8 % mod * pow9[rest - 1] % mod
            total += 9 * (first_is_d + first_not_d)
            # dominating digit 0
            total += C(L - 1, m) * pow9[rest] % mod
            total %= mod
    return total


def solve() -> int:
    ans = D(2022)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

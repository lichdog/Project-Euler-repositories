"""Project Euler 866: Tidying Up B.
https://projecteuler.net/problem=866

Summary: expected product of hexagonal segment scores for 100 pieces.
Approach: condition on the last piece placed in an interval of length n.
It splits the interval into independent left and right parts and contributes
the factor n(2n-1), so E_0=1 and
E_n=n(2n-1)/n * sum_i E_i E_(n-1-i).  This gives E_4=994; evaluating the
recurrence modulo 987654319 (division by n is modular inverse) gives E_100.
Answer: 492401720
"""

MOD = 987_654_319


def expected_mod(n):
    e = [0] * (n + 1)
    e[0] = 1
    for length in range(1, n + 1):
        conv = sum(e[i] * e[length - 1 - i] for i in range(length)) % MOD
        e[length] = length * (2 * length - 1) % MOD * conv % MOD
        e[length] = e[length] * pow(length, MOD - 2, MOD) % MOD
    return e[n]


def solve():
    assert expected_mod(4) == 994
    ans = expected_mod(100)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Problem 383: Count i <= 10^18 with v5((2i-1)!) < 2*v5(i!).
https://projecteuler.net/problem=383
Approach: Legendre's formula in base 5 turns the inequality into
s5(2i-1) >= 2*s5(i), where s5 is the base-5 digit sum.  A digit DP over
the base-5 digits of i tracks the carry in forming 2i-1 and the digit-sum
difference.
"""


def _count(n):
    digits = []
    x = n
    while x:
        digits.append(x % 5)
        x //= 5
    digits = [0] + (digits[::-1] or [0])  # extra leading position for 2i-1
    # dp[(tight, carry_out, diff)] ; carry_out is k_{j+1} in
    # 2*d_j + k_j = e_j + 5*k_{j+1}, with k_0 = -1 required at the end.
    # diff = sum(e_j - 2*d_j) over processed (higher) positions.
    offset = 400
    dp = {(1, 0, 0): 1}
    for pos, bound in enumerate(digits):
        ndp = {}
        for (tight, carry_out, diff), val in dp.items():
            maxd = bound if tight else 4
            for d in range(maxd + 1):
                ntight = 1 if (tight and d == bound) else 0
                for carry_in in (-1, 0, 1):
                    e = 2 * d + carry_in - 5 * carry_out
                    if 0 <= e <= 4:
                        key = (ntight, carry_in, diff + e - 2 * d)
                        ndp[key] = ndp.get(key, 0) + val
        dp = ndp
    total = 0
    for (tight, carry_in, diff), val in dp.items():
        # carry_in here is k_0, which must equal -1; diff >= 0 is the
        # required inequality.  i=0 is not counted: it gives diff<0
        # under this encoding, and is excluded explicitly by the
        # carry condition check in testing.
        if carry_in == -1 and diff >= 0:
            total += val
    return total


def solve():
    return _count(10 ** 18)


if __name__ == "__main__":
    print(solve())

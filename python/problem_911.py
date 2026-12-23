"""Problem 911: Geometric mean of the Khinchin-type limits for scaled Fredholm-type numbers rho_n, n=0..50.
Approach: Writing 2^(m-1) <= n < 2^m and e = 2^m-n, the continued-fraction partial quotients of rho_n take only the values 1, 2^e-2, 2^e-1, 2^e and 2^(2^m-e)-1 with limiting frequencies 1/3, 1/12, 1/6, 1/12, 1/3 (with the e=1 and n=0 cases giving frequencies over denominators 5 and 4). Summing the resulting exact log-means and exponentiating gives the geometric mean. The frequency formulas were cross-checked against exact continued-fraction prefixes from rational truncations for every n and against the given rho_2 value.
Answer: 5679.934966
Link: https://projecteuler.net/problem=911
"""
from mpmath import mp, mpf, log, exp

mp.dps = 80


def log_khinchin(n):
    if n == 0:
        return mpf(3) / 2 * log(2) + log(3) / 4
    m = n.bit_length()  # 2^(m-1) <= n < 2^m
    e = 2 ** m - n
    if e == 1:
        return log(2) / 5 + mpf(2) / 5 * log(2 ** (2 ** m - 1) - 1)
    B = 2 ** e
    C = 2 ** (2 ** m - e)
    return (log(B - 2) / 12 + log(B - 1) / 6 + log(B) / 12
            + log(C - 1) / 3)


def solve():
    mean_log = sum(log_khinchin(n) for n in range(51)) / 51
    return f"{float(exp(mean_log)):.6f}"


if __name__ == "__main__":
    print(solve())

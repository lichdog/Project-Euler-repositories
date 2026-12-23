"""Problem 684: Inverse Digit Sum.
https://projecteuler.net/problem=684
Approach: The smallest number with digit sum n = 9q + r is (r+1) * 10^q - 1.
Summing this closed form over n = 1..k with k = 9Q + R gives
S(k) = 5(10^Q - 1) - 9Q + 10^Q (R+1)(R+2)/2 - (R+1), evaluated modulo
1,000,000,007 for the Fibonacci numbers f_2..f_90.
"""

MOD = 1_000_000_007


def digit_sum_total(k):
    q, r = divmod(k, 9)
    pow10 = pow(10, q, MOD)
    total = (
        5 * (pow10 - 1)
        - 9 * q
        + pow10 * (r + 1) * (r + 2) // 2
        - (r + 1)
    )
    return total % MOD


def solve():
    fib = [0, 1]
    for _ in range(2, 91):
        fib.append(fib[-1] + fib[-2])
    return sum(digit_sum_total(fib[i]) for i in range(2, 91)) % MOD


if __name__ == "__main__":
    print(solve())

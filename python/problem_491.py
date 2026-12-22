"""Problem 491: Count 20-digit numbers using every digit twice and divisible by 11.
https://projecteuler.net/problem=491
Approach: Divisibility by 11 fixes the sum of digits in even positions modulo 11; count assignments of digit copies to even/odd positions with multinomial weights, then exclude a leading zero.
"""
from math import comb, factorial


def count_with_even_sum(target_mod, first_digit_zero=False):
    """Count sequences by choosing which copies go to the 10 even positions.

    Positions are indexed from the left starting at 1; even positions are
    2,4,...,20.  If first_digit_zero, one zero is fixed in position 1 (odd),
    leaving 9 odd positions to fill.
    """
    odd_slots = 9 if first_digit_zero else 10
    # dp[even_used][odd_used][even_sum_mod] = number of ways, where choosing
    # t copies of a digit for even positions contributes comb(remaining, t)
    # style multinomial factors accumulated digit by digit below instead:
    # we accumulate factorials at the end, so dp stores 1/(prod factorials).
    # Use integer arithmetic by weighting with multinomial coefficients
    # incrementally: when adding a new digit, choose positions for its copies
    # among the slots used so far plus its own.
    dp = {(0, 0, 0): 1}
    for d in range(10):
        copies = 2 - (1 if first_digit_zero and d == 0 else 0)
        ndp = {}
        for (e, o, s), val in dp.items():
            for t in range(copies + 1):  # copies of d in even positions
                u = copies - t            # copies of d in odd positions
                if e + t > 10 or o + u > odd_slots:
                    continue
                ways = val * comb(e + t, t) * comb(o + u, u)
                key = (e + t, o + u, (s + t * d) % 11)
                ndp[key] = ndp.get(key, 0) + ways
        dp = ndp
    return dp.get((10, odd_slots, target_mod), 0)


def solve():
    # Total digit sum is 90.  With E = sum in even positions, the alternating
    # sum (odd - even) = 90 - 2E must be divisible by 11, so E = 1 (mod 11).
    return count_with_even_sum(1) - count_with_even_sum(1, first_digit_zero=True)


if __name__ == "__main__":
    print(solve())

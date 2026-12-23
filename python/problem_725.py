"""Sum of digit-sum numbers with up to 2020 digits, modulo 10^16.

https://projecteuler.net/problem=725

A digit-sum number has total digit sum 2d for some d in 1..9 and at
least one digit equal to d.  For each d we count, by length, the
numbers with digit sum 2d minus those with digit sum 2d and no digit
d, keeping both the count and the sum of the numbers modulo 10^16.
Appending a digit is a sliding-window convolution over the digit sum
(only sums up to 18 matter), so each length costs O(18) operations
using prefix sums; the weighted digit contribution uses
sum_{digit} digit * count[sum-digit], also via prefix sums.

Answer: 4598797036650685
"""

MOD = 10**16
MAX_SUM = 18


def transition(count, total, forbidden):
    """Append one digit (0..9, except `forbidden` if not None).

    count[s], total[s]: count and sum (mod MOD) of numbers so far with
    digit sum s.  Returns the corresponding arrays one digit longer.
    """
    # Prefix sums of count, index*count, and total.
    pref_c = [0] * (MAX_SUM + 2)
    pref_ic = [0] * (MAX_SUM + 2)
    pref_t = [0] * (MAX_SUM + 2)
    for s in range(MAX_SUM + 1):
        pref_c[s + 1] = (pref_c[s] + count[s]) % MOD
        pref_ic[s + 1] = (pref_ic[s] + s * count[s]) % MOD
        pref_t[s + 1] = (pref_t[s] + total[s]) % MOD

    def window(pref, s):
        lo = max(0, s - 9)
        return (pref[s + 1] - pref[lo]) % MOD

    new_count = [0] * (MAX_SUM + 1)
    new_total = [0] * (MAX_SUM + 1)
    for s in range(MAX_SUM + 1):
        c = window(pref_c, s)
        # Sum over appended digit g of g * count[s-g]
        #   = s * sum count[t] - sum t * count[t] over the window.
        weighted = (s * c - window(pref_ic, s)) % MOD
        t = (10 * window(pref_t, s) + weighted) % MOD
        if forbidden is not None and s >= forbidden:
            # Remove the terms where the appended digit equals forbidden.
            c = (c - count[s - forbidden]) % MOD
            t = (t - (10 * total[s - forbidden]
                      + forbidden * count[s - forbidden])) % MOD
        new_count[s] = c
        new_total[s] = t
    return new_count, new_total


def initial(forbidden):
    """One-digit numbers (leading digit nonzero)."""
    count = [0] * (MAX_SUM + 1)
    total = [0] * (MAX_SUM + 1)
    for digit in range(1, 10):
        if digit == forbidden:
            continue
        count[digit] = 1
        total[digit] = digit
    return count, total


def S(n):
    # Unrestricted DP plus one forbidden-digit DP per d = 1..9.
    states = [initial(None)] + [initial(d) for d in range(1, 10)]
    answer = 0
    for length in range(1, n + 1):
        if length > 1:
            states = [transition(c, t, None if i == 0 else i)
                      for i, (c, t) in enumerate(states)]
        unrestricted_total = states[0][1]
        for d in range(1, 10):
            answer = (answer + unrestricted_total[2 * d]
                      - states[d][1][2 * d]) % MOD
    return answer


def solve():
    assert S(3) == 63270
    assert S(7) == 85499991450
    return S(2020)


if __name__ == "__main__":
    print(solve())

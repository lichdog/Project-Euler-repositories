"""
Project Euler 760: Sum over Bitwise Operators
https://projecteuler.net/problem=760

Sum, over all splits of all n up to 10^18, of
(k xor (n-k)) + (k or (n-k)) + (k and (n-k)), modulo 1,000,000,007.

Approach: bit by bit, the three operators contribute 0 for bits
(0,0) and 2 for the other three combinations, so the summand is
2 * (k or (n-k)).  Writing a = k and b = n-k, the sum is
2 * sum_{a,b >= 0, a+b <= N} (a or b).  This is evaluated by a
digit DP over bits from low to high with two state bits: the carry
when adding a + b, and the borrow when checking a + b <= N.  The DP
tracks, for each state, the number of pairs and the sum of (a or b)
over the bits processed so far, using exact Python integers.
This gives G(10) = 754 and G(100) = 583766.

Answer: 172747503
"""

MOD = 1_000_000_007


def solve() -> int:
    n = 10**18
    # dp[(carry, borrow)] = [count, sum of (a or b) so far]
    dp = {(0, 0): [1, 0]}
    for bit in range(62):
        n_bit = (n >> bit) & 1
        new = {}
        for (carry, borrow), (count, total) in dp.items():
            for a_bit in (0, 1):
                for b_bit in (0, 1):
                    s = a_bit + b_bit + carry
                    sum_bit = s & 1
                    carry_out = s >> 1
                    # Borrow when subtracting a+b from n at this bit.
                    borrow_out = 1 if sum_bit + borrow > n_bit else 0
                    key = (carry_out, borrow_out)
                    add = count * ((a_bit | b_bit) << bit)
                    entry = new.setdefault(key, [0, 0])
                    entry[0] += count
                    entry[1] += total + add
        dp = new
    # Valid pairs: no final carry, no final borrow.
    or_sum = dp[(0, 0)][1]
    answer = (2 * or_sum) % MOD
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

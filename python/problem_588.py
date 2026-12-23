"""Problem 588: Sum of odd quintinomial coefficient counts at powers of ten.
https://projecteuler.net/problem=588
Approach: Work modulo 2. Writing the exponent in binary, each set bit
contributes a digit 0..4 at that bit position; an output exponent is odd
exactly when the number of digit assignments producing it is odd. Scanning
output bits from low to high, the parity pattern over the five possible
carries is a 32-state automaton, and a small DP counts output exponents by
their final parity pattern.
"""


def odd_coefficients(k):
    # dp[mask] = number of output-bit prefixes giving carry-parity mask,
    # where bit c of the mask is the parity of assignments reaching carry c.
    dp = {1: 1}
    for bit in range(k.bit_length() + 4):
        allowed = range(5) if (k >> bit) & 1 else (0,)
        nd = {}
        for mask, count in dp.items():
            for out_bit in (0, 1):
                new_mask = 0
                for carry in range(5):
                    if not (mask >> carry) & 1:
                        continue
                    for digit in allowed:
                        rest = carry + digit - out_bit
                        if rest >= 0 and rest % 2 == 0 and rest // 2 < 5:
                            new_mask ^= 1 << (rest // 2)
                if new_mask:
                    nd[new_mask] = nd.get(new_mask, 0) + count
        dp = nd
    return sum(count for mask, count in dp.items() if mask & 1)


def solve():
    return sum(odd_coefficients(10**k) for k in range(1, 19))


if __name__ == "__main__":
    print(solve())

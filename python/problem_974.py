"""Problem 974: The 10^16-th integer using only odd digits, each odd digit
occurring an odd number of times, divisible by 105.
Approach: Digit DP over remaining positions, parity mask of the five odd
digits, and residues mod 7 and mod 3 (divisibility by 5 forces the last
digit to be 5, which the DP also enforces through the mask/residues only
in combination with a final-digit restriction). Counts are capped above
10^16; lengths are tried in increasing order and the answer is then built
digit by digit in lexicographic (= numeric, for fixed length) order.
Answer: 13313751171933973557517973175
Link: https://projecteuler.net/problem=974
"""
from functools import lru_cache

DIGITS = (1, 3, 5, 7, 9)
CAP = 10 ** 17


@lru_cache(maxsize=None)
def completions(rem, mask, mod7, mod3):
    """Ways to fill rem more positions (the last of them must be 5)."""
    if rem == 0:
        return 1 if mask == 31 and mod7 == 0 and mod3 == 0 else 0
    total = 0
    choices = (5,) if rem == 1 else DIGITS
    for d in choices:
        total += completions(rem - 1, mask ^ (1 << DIGITS.index(d)),
                             (mod7 * 10 + d) % 7, (mod3 + d) % 3)
        if total >= CAP:
            return CAP
    return total


def theta(n):
    length = 5
    while True:
        count = completions(length, 0, 0, 0)
        if n > count:
            n -= count
            length += 2  # five odd counts sum to an odd length >= 5
            continue
        break
    out = []
    mask = mod7 = mod3 = 0
    for pos in range(length):
        rem_after = length - pos - 1
        choices = (5,) if rem_after == 0 else DIGITS
        for d in choices:
            nmask = mask ^ (1 << DIGITS.index(d))
            nmod7 = (mod7 * 10 + d) % 7
            nmod3 = (mod3 + d) % 3
            c = completions(rem_after, nmask, nmod7, nmod3)
            if n > c:
                n -= c
            else:
                out.append(str(d))
                mask, mod7, mod3 = nmask, nmod7, nmod3
                break
    return int("".join(out))


def solve():
    assert theta(1) == 1117935
    assert theta(10 ** 3) == 11137955115
    return theta(10 ** 16)


if __name__ == "__main__":
    print(solve())

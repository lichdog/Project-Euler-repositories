"""Problem 961: Count first-player wins in the digit-deletion game below 10^18.
Approach: Only the zero/nonzero pattern of the decimal expansion matters.
Patterns of length up to 18 (first bit nonzero) are evaluated by memoised
recursion: delete one bit, strip leading zeros, and the empty pattern loses.
A winning pattern of length L with m nonzero digits represents 9^m numbers,
so summing 9^m over winning patterns of lengths 1..18 counts W(10^18).
Answer: 166666666689036288
Link: https://projecteuler.net/problem=961
"""
from functools import lru_cache


@lru_cache(maxsize=None)
def _win(mask, length):
    if length == 0 or mask == 0:
        return False
    for i in range(length):
        p = length - 1 - i
        high = mask >> (p + 1)
        low = mask & ((1 << p) - 1) if p else 0
        nmask = (high << p) | low
        nlen = length - 1
        while nlen > 0 and not (nmask >> (nlen - 1)) & 1:
            nlen -= 1
            nmask &= (1 << nlen) - 1 if nlen else 0
        if not _win(nmask, nlen):
            return True
    return False


def W(max_length):
    total = 0
    for length in range(1, max_length + 1):
        for mask in range(1 << (length - 1), 1 << length):
            if _win(mask, length):
                total += 9 ** bin(mask).count("1")
    return total


def solve():
    return W(18)


if __name__ == "__main__":
    print(solve())

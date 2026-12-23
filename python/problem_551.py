"""Problem 551: The trillionth-scale term of a sequence whose increments are digit sums.
https://projecteuler.net/problem=551
Approach: For a decimal block, the time to leave the block depends only on its size, the digit sum of the higher part, and the entry offset; memoise those block exits and recurse digit by digit to consume exactly the required number of steps.
"""
from functools import lru_cache


@lru_cache(maxsize=None)
def exit_block(k, h, x):
    """Steps and overshoot when leaving a block of size 10**k at offset x.

    h is the digit sum of the part of the number above this block, so the
    increment inside the block is h plus the digit sum of the offset.
    """
    if x >= 10**k:
        return (0, x - 10**k)
    if k == 1:
        steps = 0
        while x < 10:
            x += h + x
            steps += 1
        return (steps, x - 10)
    block = 10 ** (k - 1)
    digit, y = divmod(x, block)
    total = 0
    while digit < 10:
        steps, y = exit_block(k - 1, h + digit, y)
        total += steps
        digit += 1
    return (total, y)


def advance(a, steps):
    """Return the value after `steps` increments of the digit sum."""
    # A generous number of digits: each increment is below 200 here.
    k = len(str(a + 200 * steps)) + 1

    def rec(k, h, x, steps):
        if steps == 0:
            return x
        if k == 1:
            while steps:
                x += h + x
                steps -= 1
            return x
        block = 10 ** (k - 1)
        digit, y = divmod(x, block)
        while True:
            exit_steps, overshoot = exit_block(k - 1, h + digit, y)
            if steps < exit_steps:
                return digit * block + rec(k - 1, h + digit, y, steps)
            steps -= exit_steps
            digit += 1
            y = overshoot
            if steps == 0:
                return digit * block + y

    return rec(k, 0, a, steps)


def solve():
    # a_1 = 1 and a_{n+1} - a_n is the digit sum of a_n for n >= 1.
    return advance(1, 10**15 - 1)


if __name__ == "__main__":
    print(solve())

"""Problem 315: Difference in segment transitions between two digital-root clocks fed the primes between 10^7 and 2*10^7. https://projecteuler.net/problem=315
Approach: Segment sets for the digits (with 7 using the top-left segment, as in the statement's example) give Sam's cost as twice the segment counts of the digital-root sequence and Max's cost from symmetric differences between successive right-aligned displays; both are evaluated for all such primes at once with NumPy.
Answer: 13625242
"""
import numpy as np

# Segments: top, upper-left, upper-right, middle, lower-left, lower-right, bottom.
_SEGMENTS = {
    0: {0, 1, 2, 4, 5, 6},
    1: {2, 5},
    2: {0, 2, 3, 4, 6},
    3: {0, 2, 3, 5, 6},
    4: {1, 2, 3, 5},
    5: {0, 1, 3, 5, 6},
    6: {0, 1, 3, 4, 5, 6},
    7: {0, 1, 2, 5},
    8: {0, 1, 2, 3, 4, 5, 6},
    9: {0, 1, 2, 3, 5, 6},
    10: set(),  # blank
}
_COUNT = np.array([len(_SEGMENTS[d]) for d in range(11)], dtype=np.int64)
_DIFF = np.array(
    [[len(_SEGMENTS[a] ^ _SEGMENTS[b]) for b in range(11)] for a in range(11)],
    dtype=np.int64,
)

def _digits(values):
    """Right-aligned digits in 8 positions, leading positions blank (10)."""
    digits = np.empty((len(values), 8), dtype=np.int64)
    x = values.copy()
    for pos in range(7, -1, -1):
        digits[:, pos] = x % 10
        x //= 10
    width = np.ones(len(values), dtype=np.int64)
    threshold = 10
    while threshold <= 10 ** 7:
        width += values >= threshold
        threshold *= 10
    for pos in range(8):
        digits[width <= 7 - pos, pos] = 10
    return digits

def _sequence_costs(values):
    """(Sam, Max) transition counts for an array of starting values."""
    sam = np.zeros(len(values), dtype=np.int64)
    max_cost = np.zeros(len(values), dtype=np.int64)
    current = values.copy()
    active = np.ones(len(values), dtype=bool)
    prev_digits = None
    while np.any(active):
        digits = _digits(current)
        seg = _COUNT[digits].sum(axis=1)
        sam += np.where(active, 2 * seg, 0)
        if prev_digits is None:
            max_cost += seg  # turn on from blank
        else:
            trans = _DIFF[prev_digits, digits].sum(axis=1)
            max_cost += np.where(active, trans, 0)
        finished = active & (current < 10)
        max_cost += np.where(finished, seg, 0)  # final turn-off
        active &= ~finished
        prev_digits = digits
        x = current.copy()
        digit_sum = np.zeros(len(x), dtype=np.int64)
        while np.any(x):
            digit_sum += x % 10
            x //= 10
        current = digit_sum
    return sam, max_cost

def solve():
    lo, hi = 10 ** 7, 2 * 10 ** 7
    sieve = np.ones(hi + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(hi ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = False
    primes = np.flatnonzero(sieve[lo:hi + 1]).astype(np.int64) + lo
    sam, max_cost = _sequence_costs(primes)
    return int(np.sum(sam - max_cost))

if __name__ == "__main__":
    print(solve())

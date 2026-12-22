"""Problem 472: Last eight digits of the sum, over row lengths up to 10^12, of the number of optimal first seats in the comfortable-distance process.
https://projecteuler.net/problem=472
Approach: An edge segment of m seats eventually holds floor(m/2) minus half the distance from m to the nearest power of two (with the segment of length 1 exceptional).  Hence, apart from first seats leaving a side segment of length 1, optimal first seats are exactly those whose two side lengths have offsets from their nearest powers of two of the same sign and whose nearest-power sum is closest to the total side length.  Counting those offset pairs for every pair of powers of two, with a piecewise-quadratic count of pairs under a sum bound, gives the total over all row lengths at once.
Answer: {ans}
"""
import bisect

def _count_le(a_max, b_max, bound):
    """Pairs (a,b) with 0<=a<=a_max, 0<=b<=b_max, a+b<=bound."""
    if bound < 0:
        return 0
    bound = min(bound, a_max + b_max)
    a_top = min(a_max, bound)
    split = min(a_top, bound - b_max)
    total = 0
    if split >= 0:
        total += (split + 1) * (b_max + 1)
        start = split + 1
    else:
        start = 0
    if start <= a_top:
        count = a_top - start + 1
        total += count * (bound + 1) - (start + a_top) * count // 2
    return total

def _total_pairs(limit):
    """Optimal ordered side-length pairs (x,y) with x+y<=limit."""
    powers = [0] + [1 << k for k in range(1, 45)]
    sums = sorted({p + q for p in powers for q in powers})
    total = 0
    for p in powers:
        if p == 0:
            u_min = u_max = 0
        else:
            u_min = 3 * p // 4 + 1 - p
            u_max = 3 * p // 2 - p
        for q in powers:
            if q == 0:
                v_min = v_max = 0
            else:
                v_min = 3 * q // 4 + 1 - q
                v_max = 3 * q // 2 - q
            s = p + q
            idx = bisect.bisect_left(sums, s)
            next_sum = sums[idx + 1] if idx + 1 < len(sums) else None
            prev_sum = sums[idx - 1] if idx > 0 else None
            # Nonnegative offsets: their sum may not pass halfway to the
            # next attainable power sum, nor the overall limit.
            bound = (next_sum - s) // 2 if next_sum is not None else 10 ** 30
            bound = min(bound, limit - s)
            count_pos = _count_le(u_max, v_max, bound)
            # Nonpositive offsets, symmetrically, also respecting x+y<=limit.
            bound_neg = (s - prev_sum) // 2 if prev_sum is not None else 10 ** 30
            min_magnitude = max(0, s - limit)
            if min_magnitude > bound_neg:
                count_neg = 0
            else:
                count_neg = (_count_le(-u_min, -v_min, bound_neg)
                             - _count_le(-u_min, -v_min, min_magnitude - 1))
            count = count_pos + count_neg
            if count_pos > 0 and min_magnitude == 0:
                count -= 1  # the zero-offset pair was counted twice
            total += count
    # Pairs with a side segment of length 1: optimal exactly when the
    # other side has length 0 or a power of two at least 2.
    with_one = (1 if limit >= 1 else 0) + sum(
        1 for k in range(1, 60) if 1 + (1 << k) <= limit)
    return total + 2 * with_one

def solve(limit=10 ** 12):
    return f"{_total_pairs(limit - 1) % 10 ** 8:08d}"

if __name__ == "__main__":
    print(solve())

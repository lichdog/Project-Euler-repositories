"""Problem 375: Sum of subarray minimums for a periodic pseudo-random sequence.
https://projecteuler.net/problem=375
Approach: The generator cycles from its first term.  Each position in the
cycle contributes its value times the distances to the previous smaller and
next smaller-or-equal elements, found with monotonic stacks on a doubled
cycle; boundary occurrences and the global minimum are corrected directly.
"""
from array import array


def _cycle():
    mod = 50515093
    x = 290797
    first = None
    seq = array("I")
    while True:
        x = x * x % mod
        if first is None:
            first = x
        elif x == first:
            break
        seq.append(x)
    return seq


def solve(n=2_000_000_000):
    seq = _cycle()
    length = len(seq)
    doubled = seq + seq
    left_dist = [0] * length
    stack = []
    for i, value in enumerate(doubled):
        while stack and doubled[stack[-1]] >= value:
            stack.pop()
        if i >= length:
            left_dist[i - length] = i - stack[-1] if stack else None
        stack.append(i)
    right_dist = [0] * length
    stack = []
    for i in range(2 * length - 1, -1, -1):
        value = doubled[i]
        while stack and doubled[stack[-1]] > value:
            stack.pop()
        if i < length:
            right_dist[i] = stack[-1] - i if stack else None
        stack.append(i)

    total = 0
    for i, value in enumerate(seq):
        occurrences = (n - 1 - i) // length + 1 if i < n else 0
        if occurrences == 0:
            continue
        ld, rd = left_dist[i], right_dist[i]
        if ld is None or rd is None:
            # Unique global minimum: sum over its occurrences directly.
            # Positions p = i + t*length, contribution value*(p+1)*(n-p).
            # Sum as a quadratic in t.
            a = i + 1
            b = n - i
            # (a + tL)(b - tL) = ab + (b-a)L t - L^2 t^2
            cnt = occurrences
            sum_t = cnt * (cnt - 1) // 2
            sum_t2 = (cnt - 1) * cnt * (2 * cnt - 1) // 6
            total += value * (cnt * a * b + (b - a) * length * sum_t
                              - length * length * sum_t2)
            continue
        total += occurrences * value * ld * rd
        # First occurrence: left choices truncated by the start.
        if ld > i + 1:
            total -= value * (ld - (i + 1)) * rd
        # Last occurrence: right choices truncated by the end.
        last_pos = i + (occurrences - 1) * length
        right_choices = n - last_pos
        if rd > right_choices:
            total -= value * ld * (rd - right_choices)
    return total


if __name__ == "__main__":
    print(solve())

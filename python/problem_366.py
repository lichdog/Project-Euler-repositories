"""Problem 366: Sum of maximal winning first takes in the Fibonacci stone game.
https://projecteuler.net/problem=366
Approach: In the interval between consecutive Fibonacci numbers, the optimal
take leaves a sum of every second Fibonacci number; the interval splits into
O(log n) arithmetic-progression segments, summed directly.
"""


def _fibs(limit):
    fibs = [1, 2]
    while fibs[-1] <= limit:
        fibs.append(fibs[-1] + fibs[-2])
    return fibs


def solve(limit=10 ** 18):
    fibs = _fibs(limit)
    total = 0
    for k in range(len(fibs) - 1):
        lo = fibs[k]
        hi = min(fibs[k + 1] - 1, limit)
        if lo > hi:
            continue
        # Segments indexed by j: leave L_j = f[k] + f[k-2] + ... + f[k-2j].
        leave = lo
        prev_end = lo - 1
        j = 0
        while k - 2 * j >= 0:
            if j > 0:
                leave += fibs[k - 2 * j]
            seg_start = max(leave, prev_end + 1)
            seg_end = min(leave + (fibs[k - 2 * j] - 1) // 2, hi)
            if seg_start <= seg_end:
                cnt = seg_end - seg_start + 1
                # Sum of (n - leave) for n in the segment.
                total += cnt * (seg_start + seg_end - 2 * leave) // 2
                prev_end = seg_end
            if prev_end >= hi:
                break
            j += 1
    return total % 10 ** 8


if __name__ == "__main__":
    print(solve())

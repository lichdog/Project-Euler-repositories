"""Problem 426: Sum of squares of final soliton sizes in a box-ball system.
https://projecteuler.net/problem=426
Approach: Repeatedly delete a smallest run in the alternating occupied/empty run sequence, recording its length as a soliton size and merging its two neighbours into left + right - deleted (deleting an end run together with its neighbour); a bucket queue by run length makes this linearithmic-free.
"""
from array import array


def _sum_squares(val, buckets):
    m = len(val)
    left = array("i", range(-1, m - 1))
    right = array("i", range(1, m + 1))
    if m:
        right[m - 1] = -1
    alive = bytearray(b"\x01") * m
    seq_len = m
    head = 0
    cur = 1
    ans = 0
    while seq_len > 1:
        while True:
            bucket = buckets[cur]
            i = -1
            while bucket:
                cand = bucket.pop()
                if alive[cand] and val[cand] == cur:
                    i = cand
                    break
            if i >= 0:
                break
            cur += 1
        ans += cur * cur
        l = left[i]
        r = right[i]
        alive[i] = 0
        seq_len -= 2
        if l == -1:
            alive[r] = 0
            head = right[r]
            if head != -1:
                left[head] = -1
        elif r == -1:
            alive[l] = 0
            prev = left[l]
            if prev != -1:
                right[prev] = -1
        else:
            alive[r] = 0
            merged = val[l] + val[r] - cur
            val[l] = merged
            nxt = right[r]
            right[l] = nxt
            if nxt != -1:
                left[nxt] = l
            if merged >= len(buckets):
                buckets.extend(array("i") for _ in range(merged - len(buckets) + 1))
            buckets[merged].append(l)
    ans += val[head] * val[head]
    return ans


def solve_sequence(runs):
    val = array("i", runs)
    buckets = [array("i") for _ in range(max(runs) + 1)]
    for i, v in enumerate(runs):
        buckets[v].append(i)
    return _sum_squares(val, buckets)


def solve(n_runs=10_000_001):
    val = array("i", bytes(4 * n_runs))
    buckets = [array("i") for _ in range(65)]
    s = 290797
    for i in range(n_runs):
        v = (s & 63) + 1
        val[i] = v
        buckets[v].append(i)
        s = s * s % 50515093
    return _sum_squares(val, buckets)


if __name__ == "__main__":
    print(solve())

"""Problem 305: Sum of the positions of the n-th occurrence of n in the Champernowne string, for n = 3^k, k = 1..13. https://projecteuler.net/problem=305
Approach: Occurrences starting in numbers below 10^6 are found by direct search.  For larger starting numbers an occurrence spans at most two consecutive integers, so occurrences starting at a given offset in an L-digit number are counted by a digit DP over the digits of x and x+1 with borrow and carry states; binary search then locates the required occurrence.
Answer: 18174995535140
"""
from functools import lru_cache

def _start_pos(n):
    length = len(str(n))
    pos = 1
    for l in range(1, length):
        pos += 9 * 10 ** (l - 1) * l
    return pos + (n - 10 ** (length - 1)) * length

def _count_upto(limit, length, offset, pattern):
    """Occurrences of pattern starting at offset in an L-digit x <= limit."""
    d = len(pattern)
    fixed_x = {}
    for j in range(min(d, length - offset)):
        fixed_x[length - 1 - (offset + j)] = int(pattern[j])
    fixed_y = {}
    if offset + d > length:
        for j, ch in enumerate(pattern[length - offset:]):
            fixed_y[length - 1 - j] = int(ch)
        fixed_y[length] = 0  # x + 1 still has L digits; x = 10^L-1 is separate
    limit_digits = [int(ch) for ch in str(limit).rjust(length + 1, "0")]
    # dp[borrow][carry], processing digit positions from the right.
    dp = [[0, 0], [0, 0]]
    dp[0][1] = 1
    for pos in range(length + 1):
        ndp = [[0, 0], [0, 0]]
        limit_digit = limit_digits[length - pos]
        for borrow in (0, 1):
            for carry in (0, 1):
                val = dp[borrow][carry]
                if not val:
                    continue
                for dx in range(10):
                    if pos >= length and dx:
                        continue
                    if pos == length - 1 and dx == 0:
                        continue
                    if pos in fixed_x and fixed_x[pos] != dx:
                        continue
                    dy = dx + carry
                    if pos in fixed_y and fixed_y[pos] != dy % 10:
                        continue
                    borrow2 = 1 if limit_digit - borrow - dx < 0 else 0
                    ndp[borrow2][dy // 10] += val
        dp = ndp
    total = dp[0][0] + dp[0][1]
    if fixed_y and limit >= 10 ** length - 1:
        x = 10 ** length - 1
        if (str(x) + str(x + 1))[offset:offset + d] == pattern:
            total += 1
    return total

@lru_cache(maxsize=1)
def _prefix_string():
    return "".join(str(i) for i in range(1, 1000011))

def _f(n):
    pattern = str(n)
    text = _prefix_string()
    occurrences = []
    start = 0
    while True:
        idx = text.find(pattern, start)
        if idx == -1:
            break
        occurrences.append(idx + 1)
        start = idx + 1
    if len(occurrences) >= n:
        return occurrences[n - 1]
    threshold = _start_pos(10 ** 6)
    count_before = sum(1 for p in occurrences if p < threshold)
    length = 7
    while True:
        count_length = sum(
            _count_upto(10 ** length - 1, length, s, pattern)
            for s in range(length)
        )
        if count_before + count_length >= n:
            break
        count_before += count_length
        length += 1
    lo, hi = 10 ** (length - 1), 10 ** length - 1
    while lo < hi:
        mid = (lo + hi) // 2
        cnt = sum(_count_upto(mid, length, s, pattern) for s in range(length))
        if count_before + cnt >= n:
            hi = mid
        else:
            lo = mid + 1
    if lo > 10 ** (length - 1):
        count_before += sum(
            _count_upto(lo - 1, length, s, pattern) for s in range(length)
        )
    rank = n - count_before
    for s in range(length):
        if (str(lo) + str(lo + 1))[s:s + len(pattern)] == pattern:
            rank -= 1
            if rank == 0:
                return _start_pos(lo) + s
    raise AssertionError("occurrence not found")

def solve():
    return sum(_f(3 ** k) for k in range(1, 14))

if __name__ == "__main__":
    print(solve())

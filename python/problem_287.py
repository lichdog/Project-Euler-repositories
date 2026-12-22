"""Problem 287: Length of the quadtree encoding of a 2^24 by 2^24 disc image.
Approach: The bit count is 7I+2 where I is the number of mixed blocks; for each block size, mixed blocks are counted by comparing nearest and farthest corner distances to the centre, vectorised with NumPy.
Answer: 313135496
"""
import numpy as np

def solve():
    c = 1 << 23
    c2 = c * c
    internal = 1  # the root block is mixed
    s, k = 2, 1
    while s <= c:
        q = np.arange(c // s, dtype=np.int64)
        t = np.empty(2 * len(q), dtype=np.int64)
        t[0::2] = q << k
        t[1::2] = (q << k) + 1
        # t holds the smallest |dx| (likewise |dy|) over block columns.
        rem = c2 - t * t
        lim = np.sqrt(rem.astype(np.float64)).astype(np.int64)
        lim += (lim + 1) * (lim + 1) <= rem
        lim -= lim * lim > rem
        # Number of t values at most lim, using t = {qs, qs+1}.
        cnt_min = np.minimum(2 * (c // s), 2 * (lim >> k) + 1 + ((lim & (s - 1)) >= 1))
        far = t + (s - 1)
        rem2 = c2 - far * far
        lim2 = np.sqrt(np.maximum(rem2, 0).astype(np.float64)).astype(np.int64)
        lim2 += (lim2 + 1) * (lim2 + 1) <= rem2
        lim2 -= lim2 * lim2 > rem2
        lim2 = np.where(rem2 >= 0, lim2 - (s - 1), -1)
        lm = np.maximum(lim2, 0)
        cnt_max = np.where(lim2 >= 0,
                           np.minimum(2 * (c // s), 2 * (lm >> k) + 1 + ((lm & (s - 1)) >= 1)),
                           0)
        internal += int((cnt_min - cnt_max).sum())
        s *= 2
        k += 1
    return 7 * internal + 2

if __name__ == "__main__":
    print(solve())

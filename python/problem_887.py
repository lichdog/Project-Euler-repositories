"""Sum of depth-constrained searching costs.

https://projecteuler.net/problem=887

Approach: let F_d(h) be the largest range size that can be
searched in h questions when the target x may be queried only
at depth at most x+d.  With first query y, the left part has
size y and depth parameter d-1, while the right part has depth
parameter d+y-1.  Taking y as large as possible,
y = F_{d-1}(h-1), makes the depth constraint on the right
redundant, so the right part can have the full binary-search
size 2^(h-1).  Hence, for d >= 1,
    F_d(h) = F_{d-1}(h-1) + 2^(h-1),
with F_0(h) = h+1 (only the smallest remaining element can be
queried) and F_{-1}(h) = 1.  Unrolling gives F_d(h) = 2^h for
h <= d and F_d(h) = 2^h - 2^(h-d) + h - d + 1 for h >= d.
Then Q(N,d) is the least h with F_d(h) >= N, and summing over
N <= M by counting, for each h, how many N need more than
h-1 questions gives sum_N Q(N,d) = sum_{h>=1} max(0, M-F_d(h-1)).
Checks: F_1(3)=7 so Q(7,1)=3, and F_2(10)=777 so Q(777,2)=10.

Answer: 39896187138661622
"""
def F(d, h):
    if d < 0:
        return 1
    if h <= d:
        return 1 << h
    return (1 << h) - (1 << (h - d)) + h - d + 1


def Q(n, d):
    h = 0
    while F(d, h) < n:
        h += 1
    return h


def solve():
    assert Q(7, 1) == 3
    assert Q(777, 2) == 10
    m = 7 ** 10
    total = m * (m - 1) // 2  # d = 0: Q(N,0) = N-1
    for d in range(1, 8):
        h = 1
        while F(d, h - 1) < m:
            total += m - F(d, h - 1)
            h += 1
    return total


if __name__ == "__main__":
    print(solve())

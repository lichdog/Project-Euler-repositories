"""Problem 253: Find the expected maximum number of segments for a 40-piece caterpillar.
Approach: Dynamic programming over the multiset of empty gaps between placed
segments (and the two end gaps), tracking the current and maximum segment
counts.  Choosing the next empty cell uniformly gives exact transition
probabilities for extending, creating, or joining segments.
Answer: 11.492847
"""
from collections import defaultdict


def expected_maximum(n):
    # State: (segments, internal gap counts by size, end gaps, maximum).
    dp = {}
    for i in range(n):
        a, b = sorted((i, n - 1 - i))
        key = (1, (), a, b, 1)
        dp[key] = dp.get(key, 0.0) + 1.0 / n
    for placed in range(1, n):
        empty = n - placed
        ndp = defaultdict(float)
        for (segments, internal, e1, e2, maximum), prob in dp.items():
            ends = [(e1, e2), (e2, e1)] if e1 != e2 else [(e1, e2)]
            end_factor = (1 if e1 != e2 else 2) / empty
            for gap, other in ends:
                for d in range(1, gap + 1):
                    if d == 1:
                        new_segments = segments
                        new_internal = internal
                        new_ends = tuple(sorted((gap - 1, other)))
                    else:
                        new_segments = segments + 1
                        counts = list(internal)
                        while len(counts) < d - 1:
                            counts.append(0)
                        counts[d - 2] += 1
                        new_internal = tuple(counts)
                        new_ends = tuple(sorted((gap - d, other)))
                    key = (new_segments, new_internal, new_ends[0], new_ends[1],
                           max(maximum, new_segments))
                    ndp[key] += prob * end_factor
            for index, count in enumerate(internal):
                if not count:
                    continue
                gap = index + 1
                for d in range(1, gap + 1):
                    counts = list(internal)
                    counts[index] -= 1
                    if gap == 1:
                        new_segments = segments - 1
                    elif d == 1 or d == gap:
                        new_segments = segments
                        counts[gap - 2] += 1
                    else:
                        new_segments = segments + 1
                        for new_gap in (d - 1, gap - d):
                            while len(counts) < new_gap:
                                counts.append(0)
                            counts[new_gap - 1] += 1
                    while counts and counts[-1] == 0:
                        counts.pop()
                    key = (new_segments, tuple(counts), e1, e2,
                           max(maximum, new_segments))
                    ndp[key] += prob * count / empty
        dp = ndp
    return sum(state[4] * prob for state, prob in dp.items())


def solve():
    return f"{expected_maximum(40):.6f}"


if __name__ == "__main__":
    print(solve())

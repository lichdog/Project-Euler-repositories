"""Largest 16-digit string describing a magic 5-gon ring using 1..10.

Approach: 10 must sit on the outside for a 16-digit string; choose and order
the five inner numbers from 1..9 and order the remaining outer numbers,
keeping rings whose five lines share a total, then rotate each description
to start at the smallest outer number and take the maximum.
Answer: 6531031914842725
"""
from itertools import combinations, permutations


def solve():
    best = ""
    for inner_set in combinations(range(1, 10), 5):
        outer_set = [x for x in range(1, 10) if x not in inner_set] + [10]
        for inner in permutations(inner_set):
            edge_sums = [inner[i] + inner[(i + 1) % 5] for i in range(5)]
            for outer in permutations(outer_set):
                totals = [outer[i] + edge_sums[i] for i in range(5)]
                if len(set(totals)) != 1:
                    continue
                lines = [(outer[i], inner[i], inner[(i + 1) % 5])
                         for i in range(5)]
                start = min(range(5), key=lambda i: outer[i])
                text = "".join(str(x) for i in range(5)
                               for x in lines[(start + i) % 5])
                if len(text) == 16 and text > best:
                    best = text
    return best


if __name__ == "__main__":
    print(solve())

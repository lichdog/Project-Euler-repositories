"""Problem 542: T(10^17), the alternating sum of maximum geometric-progression sums S(k).
https://projecteuler.net/problem=542
Approach: A geometric progression with p+1 terms and reduced ratio a/b has the form q*b^p, ..., q*a^p; for fixed a and p the best choice is b=a-1, so S(k) is the upper envelope of candidate values q*Delta(a,p) becoming available at thresholds q*a^p, where Delta=a^(p+1)-(a-1)^(p+1).  Most candidates can never reach the envelope: a reference type with larger ratio Delta/a^p already gives a bigger value before their threshold, which bounds the a, p and q that need enumerating.  The surviving records give S(k) as a step function, and the alternating sum is summed over its constant intervals.
"""
import math
from fractions import Fraction

# Reference types (a, p) on the ratio frontier, used only to prove that
# omitted candidates cannot reach the envelope.
_REFERENCES = [
    (10, 4), (10, 5), (10, 6), (10, 7), (10, 8), (10, 9), (10, 10),
    (18, 8), (18, 9), (16, 10), (25, 10), (23, 11), (17, 13),
    (35, 11), (26, 12),
]


def _type_data(a, p):
    """(threshold unit a^p, value unit Delta, ratio Delta/a^p)."""
    threshold = a**p
    delta = a ** (p + 1) - (a - 1) ** (p + 1)
    return threshold, delta, Fraction(delta, threshold)


def _records(n):
    references = [_type_data(a, p) for a, p in _REFERENCES]
    candidates = []
    for p in range(2, 57):
        if 2**p > n:
            break
        a_max = int(round(n ** (1 / p))) + 2
        while (a_max + 1) ** p <= n:
            a_max += 1
        while a_max**p > n:
            a_max -= 1
        if p <= 9:
            # The ratio for this p is below p+1.  A reference type with
            # ratio above p+1 bounds the threshold of any candidate that
            # could reach the envelope, hence bounds a.
            bounds = [
                Fraction(delta_ref * (threshold_ref + 1), threshold_ref)
                / (ratio_ref - (p + 1))
                for threshold_ref, delta_ref, ratio_ref in references
                if ratio_ref > p + 1
            ]
            if bounds:
                threshold_bound = min(bounds)
                a_bound = int(float(threshold_bound) ** (1 / p)) + 2
                while a_bound > 0 and Fraction(a_bound**p) >= threshold_bound:
                    a_bound -= 1
                while Fraction((a_bound + 1) ** p) < threshold_bound:
                    a_bound += 1
                a_max = min(a_max, a_bound)
        for a in range(2, a_max + 1):
            threshold, delta, ratio = _type_data(a, p)
            q_max = n // threshold
            for threshold_ref, delta_ref, ratio_ref in references:
                if ratio_ref > ratio:
                    # If q reached this bound, the reference type alone
                    # would give S(q*threshold - 1) >= q*delta, so this
                    # candidate could never raise the envelope.
                    bound = Fraction(
                        delta_ref * (threshold_ref + 1), threshold_ref
                    ) / (threshold * (ratio_ref - ratio))
                    q_max = min(q_max, math.ceil(bound) - 1)
            for q in range(1, q_max + 1):
                candidates.append((q * threshold, q * delta))
    candidates.sort()
    records = []
    best = 0
    for threshold, value in candidates:
        if value > best:
            records.append((threshold, value))
            best = value
    return records


def solve(n=10**17):
    records = _records(n)
    total = 0
    for index, (threshold, value) in enumerate(records):
        start = max(threshold, 4)
        end = records[index + 1][0] - 1 if index + 1 < len(records) else n
        end = min(end, n)
        if start > end:
            continue
        # Sum of (-1)^k over [start, end] is 0 for even length, else
        # (-1)^start.
        if (end - start) % 2 == 0:
            total += value if start % 2 == 0 else -value
    return total


if __name__ == "__main__":
    print(solve())

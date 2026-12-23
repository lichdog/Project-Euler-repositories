"""Problem 595: Expected shuffles to sort 52 cards by bundling consecutive runs.
https://projecteuler.net/problem=595
Approach: Only the number of bundles matters. In a random ordering of k
bundles, the number of places where consecutive bundles land next to each
other in the right order has an inclusion-exclusion distribution, which gives
transition probabilities for the bundle count. Expected remaining shuffles
then satisfy a triangular linear system solved exactly with fractions, and
the initial bundle count has the same adjacency distribution.
"""
from fractions import Fraction
from math import comb, factorial


def bundle_transitions(k):
    """Distribution of the new bundle count after shuffling k bundles."""
    result = {}
    for merges in range(k):
        count = comb(k - 1, merges) * sum(
            (-1) ** j * comb(k - 1 - merges, j) * factorial(k - merges - j)
            for j in range(k - merges)
        )
        result[k - merges] = Fraction(count, factorial(k))
    return result


def expected_shuffles(n):
    expected = [Fraction(0)] * (n + 1)
    for k in range(2, n + 1):
        transitions = bundle_transitions(k)
        expected[k] = (
            1 + sum(p * expected[k2] for k2, p in transitions.items() if k2 < k)
        ) / (1 - transitions[k])
    return sum(p * expected[k] for k, p in bundle_transitions(n).items())


def solve():
    return f"{float(expected_shuffles(52)):.8f}"


if __name__ == "__main__":
    print(solve())

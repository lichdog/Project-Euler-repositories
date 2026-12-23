"""Project Euler 856: Waiting for a Pair.
https://projecteuler.net/problem=856

Summary: expected number of cards drawn until consecutive equal ranks appear.
Approach: by symmetry the state is the numbers of ranks with 0..4 cards left
plus the remaining count of the previous rank.  A draw either matches the
previous rank (stop) or moves a rank down one count class and makes it the
previous rank; memoised recursion over this DAG gives the expectation.
Answer: 17.09661501
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def expected(c0, c1, c2, c3, c4, prev):
    counts = [c0, c1, c2, c3, c4]
    total_cards = sum(i * counts[i] for i in range(5))
    if total_cards == 0:
        return 0.0
    result = 1.0
    for i in range(1, 5):
        ranks = counts[i] - (1 if i == prev else 0)
        if ranks <= 0:
            continue
        nxt = counts.copy()
        nxt[i] -= 1
        nxt[i - 1] += 1
        result += ranks * i / total_cards * expected(*nxt, i - 1)
    return result


def solve():
    ans = f"{expected(0, 0, 0, 0, 13, -1):.8f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Count poker deals (of 1000) won by the first player.

Approach: score each five-card hand as (category, tie-break ranks), with
categories from high card to straight flush and the wheel straight handled,
then compare the two scores in each row of the data file.
Answer: 376
"""
from collections import Counter
from pathlib import Path

RANKS = {c: i for i, c in enumerate("23456789TJQKA", start=2)}


def score(hand):
    values = [RANKS[c[0]] for c in hand]
    flush = len({c[1] for c in hand}) == 1
    uniq = sorted(set(values))
    straight_high = None
    if len(uniq) == 5:
        if uniq[-1] - uniq[0] == 4:
            straight_high = uniq[-1]
        elif uniq == [2, 3, 4, 5, 14]:
            straight_high = 5
    groups = sorted(Counter(values).items(),
                    key=lambda kv: (kv[1], kv[0]), reverse=True)
    counts = [c for _, c in groups]
    grouped_ranks = tuple(v for v, _ in groups)
    if straight_high and flush:
        return (8, (straight_high,))
    if counts == [4, 1]:
        return (7, grouped_ranks)
    if counts == [3, 2]:
        return (6, grouped_ranks)
    if flush:
        return (5, tuple(sorted(values, reverse=True)))
    if straight_high:
        return (4, (straight_high,))
    if counts == [3, 1, 1]:
        return (3, grouped_ranks)
    if counts == [2, 2, 1]:
        return (2, grouped_ranks)
    if counts == [2, 1, 1, 1]:
        return (1, grouped_ranks)
    return (0, tuple(sorted(values, reverse=True)))


def solve():
    path = Path(__file__).resolve().parent / "data" / "0054_poker.txt"
    wins = 0
    for line in path.read_text().splitlines():
        cards = line.split()
        if len(cards) == 10 and score(cards[:5]) > score(cards[5:]):
            wins += 1
    return wins


if __name__ == "__main__":
    print(solve())

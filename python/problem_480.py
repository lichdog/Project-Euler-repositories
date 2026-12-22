"""Problem 480: Rank and unrank words of length at most 15 formed from a given phrase's letters, in alphabetical order.
https://projecteuler.net/problem=480
Approach: Count completions of a remaining letter multiset by a knapsack over letters with multinomial weights; use those counts to rank each given word and to unrank the combined position.
"""
from collections import Counter
from math import comb

PHRASE = "thereisasyetinsufficientdataforameaningfulanswer"
MAX_LEN = 15
LETTERS = "abcdefghijklmnopqrstuvwxyz"


def count_strings(counts, max_len):
    """Number of nonempty strings of length <= max_len from the multiset."""
    if max_len <= 0:
        return 0
    dp = [0] * (max_len + 1)
    dp[0] = 1
    for c in counts:
        if c == 0:
            continue
        ndp = [0] * (max_len + 1)
        for used in range(max_len + 1):
            if dp[used] == 0:
                continue
            for t in range(min(c, max_len - used) + 1):
                ndp[used + t] += dp[used] * comb(used + t, t)
        dp = ndp
    return sum(dp[1:])


def base_counts():
    counter = Counter(PHRASE)
    return [counter.get(ch, 0) for ch in LETTERS]


def rank(word):
    """1-based position of word in the alphabetical list."""
    counts = base_counts()
    pos = 0
    for depth, ch in enumerate(word):
        idx = ord(ch) - 97
        # Words whose prefix agrees so far but which end earlier come first:
        # the empty continuation is counted when depth > 0 via the +1 below
        # at the previous level; here add subtrees of smaller next letters.
        for j in range(idx):
            if counts[j] == 0:
                continue
            counts[j] -= 1
            pos += 1 + count_strings(counts, MAX_LEN - depth - 1)
            counts[j] += 1
        if counts[idx] == 0:
            raise ValueError(word)
        counts[idx] -= 1
        if depth > 0:
            pos += 1  # the proper prefix ending here precedes extensions
        # At depth 0 there is no empty word, so nothing is added.
    return pos + 1


def unrank(pos):
    counts = base_counts()
    word = []
    while True:
        for j in range(26):
            if counts[j] == 0:
                continue
            counts[j] -= 1
            subtree = 1 + count_strings(counts, MAX_LEN - len(word) - 1)
            if pos > subtree:
                pos -= subtree
                counts[j] += 1
                continue
            word.append(LETTERS[j])
            if pos == 1:
                return "".join(word)
            pos -= 1  # skip the word ending here, descend into extensions
            break
        else:
            raise ValueError(pos)


def solve():
    p = (rank("legionary") + rank("calorimeters") - rank("annihilate")
         + rank("orchestrated") - rank("fluttering"))
    return unrank(p)


if __name__ == "__main__":
    print(solve())

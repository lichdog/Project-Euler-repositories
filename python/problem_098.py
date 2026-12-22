"""Problem 98: Find the largest square obtainable from an anagram word pair by letter-digit substitution.
Approach: Group words by sorted letters and squares by digit pattern, then test bijective mappings.
Answer: 18769
"""
from collections import defaultdict
from math import isqrt
from pathlib import Path
def pattern(seq):
    mapping, out = {}, []
    for item in seq:
        if item not in mapping:
            mapping[item] = len(mapping)
        out.append(mapping[item])
    return tuple(out)
def solve():
    path = Path(__file__).resolve().parent / "data" / "0098_words.txt"
    words = [w.strip('"') for w in path.read_text().strip().split(",") if w.strip('"')]
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    anagram_groups = [g for g in groups.values() if len(g) > 1]
    squares_by = defaultdict(list)
    max_len = max(len(g[0]) for g in anagram_groups)
    for length in range(2, max_len + 1):
        for root in range(isqrt(10 ** (length - 1) - 1) + 1, isqrt(10 ** length - 1) + 1):
            text = str(root * root)
            squares_by[(length, pattern(text))].append(text)
    best = 0
    for group in anagram_groups:
        length = len(group[0])
        for i, first in enumerate(group):
            for second in group[i + 1:]:
                for square in squares_by.get((length, pattern(first)), []):
                    mapping = dict(zip(first, square))
                    if len(set(mapping.values())) != len(mapping):
                        continue
                    mapped = "".join(mapping[ch] for ch in second)
                    if mapped[0] == "0":
                        continue
                    value = int(mapped)
                    if isqrt(value) ** 2 == value:
                        best = max(best, int(square), value)
    return best
if __name__ == "__main__":
    print(solve())

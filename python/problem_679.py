"""Problem 679: Freefarea.
https://projecteuler.net/problem=679
Approach: Build the Aho-Corasick automaton of the four keywords FREE, FARE,
AREA and REEF. A DP over word length, automaton state and a 4-bit mask of
keywords already seen counts words in which each keyword occurs exactly
once; transitions that would repeat a keyword are discarded.
"""

KEYWORDS = ["FREE", "FARE", "AREA", "REEF"]
ALPHABET = "AEFR"


def _transitions():
    prefixes = {""}
    for word in KEYWORDS:
        for i in range(len(word)):
            prefixes.add(word[:i])
    trans = {}
    for state in prefixes:
        for ch in ALPHABET:
            s = state + ch
            ended = None
            for i, word in enumerate(KEYWORDS):
                if s.endswith(word):
                    ended = i
            for length in range(min(len(s), 3), -1, -1):
                suffix = s[len(s) - length:] if length else ""
                if suffix in prefixes:
                    trans[(state, ch)] = (suffix, ended)
                    break
    return trans


def count_words(n):
    trans = _transitions()
    dp = {("", 0): 1}
    for _ in range(n):
        ndp = {}
        for (state, mask), value in dp.items():
            for ch in ALPHABET:
                nstate, ended = trans[(state, ch)]
                nmask = mask
                if ended is not None:
                    if mask >> ended & 1:
                        continue
                    nmask |= 1 << ended
                key = (nstate, nmask)
                ndp[key] = ndp.get(key, 0) + value
        dp = ndp
    return sum(v for (_, mask), v in dp.items() if mask == 0b1111)


def solve():
    return count_words(30)


if __name__ == "__main__":
    print(solve())

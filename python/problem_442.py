"""Problem 442: The 10^18-th positive integer whose decimal form contains no power of 11 above 1 as a substring.
https://projecteuler.net/problem=442
Approach: An Aho-Corasick automaton for the forbidden substrings (decimal powers of 11) drives a digit DP counting completions from each state; the answer is then built digit by digit.
"""
from collections import deque

def _automaton(max_len):
    patterns = []
    value = 11
    while len(str(value)) <= max_len:
        patterns.append(str(value))
        value *= 11
    nxt = [{}]
    fail = [0]
    bad = [False]
    for pat in patterns:
        state = 0
        for ch in pat:
            d = ord(ch) - 48
            if d not in nxt[state]:
                nxt[state][d] = len(nxt)
                nxt.append({})
                fail.append(0)
                bad.append(False)
            state = nxt[state][d]
        bad[state] = True
    queue = deque()
    for d in range(10):
        child = nxt[0].get(d)
        if child is None:
            nxt[0][d] = 0
        else:
            fail[child] = 0
            queue.append(child)
    while queue:
        state = queue.popleft()
        bad[state] = bad[state] or bad[fail[state]]
        for d in range(10):
            child = nxt[state].get(d)
            if child is None:
                nxt[state][d] = nxt[fail[state]][d]
            else:
                fail[child] = nxt[fail[state]][d]
                queue.append(child)
    trans = [[nxt[s][d] for d in range(10)] for s in range(len(nxt))]
    return trans, bad

def nth_eleven_free(n):
    # The answer has at most 19 digits for n <= 10^18 (density is positive
    # and 10^19 numbers contain far more than 10^18 eleven-free ones);
    # allow 25 digits of patterns to be safe and let the count decide.
    trans, bad = _automaton(25)
    states = len(trans)
    cap = n + 1
    # dp[rem][state] = number of ways to fill rem further digits.
    dp = [[0] * states for _ in range(26)]
    for s in range(states):
        dp[0][s] = 0 if bad[s] else 1
    for rem in range(1, 26):
        prev, cur = dp[rem - 1], dp[rem]
        for s in range(states):
            if bad[s]:
                continue
            total = 0
            row = trans[s]
            for d in range(10):
                total += prev[row[d]]
                if total >= cap:
                    total = cap
                    break
            cur[s] = total
    length = 1
    while True:
        count = sum(dp[length - 1][trans[0][d]] for d in range(1, 10))
        if n <= count:
            break
        n -= count
        length += 1
    digits = []
    state = 0
    for pos in range(length):
        rem = length - pos - 1
        for d in range(1 if pos == 0 else 0, 10):
            ns = trans[state][d]
            count = dp[rem][ns]
            if n <= count:
                digits.append(str(d))
                state = ns
                break
            n -= count
    return int("".join(digits))

def solve():
    return nth_eleven_free(10 ** 18)

if __name__ == "__main__":
    print(solve())

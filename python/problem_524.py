"""Problem 524: First Sort II, R(12^12).
https://projecteuler.net/problem=524
Approach: In a permutation, an element with s smaller elements before
it contributes 0 if it is a new maximum and 2^s otherwise; F is the
sum of the contributions.  F is odd exactly when 1 is not first, and
prepending 1 to a permutation with every entry incremented doubles F
without changing the lexicographic index, so R(2k) = R(k) and
12^12 = 2^24 * 3^12 reduces to k = 531441.  The maximum of F on
length n is 2^(n-1) - 1, so n >= 21; a longer permutation with odd F
does not start with 1 and has index above 21!, so it suffices to find
the lexicographically smallest permutation of 1..21 with F = k.

A deterministic local search (swaps and insertions, scored by
|F - k| then lexicographic order) from patterned starts finds such a
permutation.  Its optimality is then proved exactly: a smaller
permutation would first differ from it at some position, giving one
of finitely many alternative prefixes.  For a fixed prefix, a
remaining element v > current maximum can contribute 0 or 2^s, and
v below the maximum must contribute 2^s, where s ranges from the
number of smaller elements already used to v - 1 (the largest element
contributes 0).  A subset-sum bitset over these options shows that
for every alternative prefix the remaining total cannot be formed,
so no smaller permutation exists.  If that certificate ever failed,
an exact lexicographic depth-first search with the same subset-sum
pruning is used as a fallback.
"""
import math


def _contribution_sum(perm):
    total = 0
    maximum = 0
    used = 0
    for v in perm:
        if v > maximum:
            maximum = v
        else:
            total += 1 << (used & ((1 << (v - 1)) - 1)).bit_count()
        used |= 1 << (v - 1)
    return total


def _rank(perm):
    remaining = sorted(perm)
    rank = 1
    for i, v in enumerate(perm):
        d = remaining.index(v)
        rank += d * math.factorial(len(perm) - 1 - i)
        remaining.pop(d)
    return rank


def _construction(k):
    """Permutation with F = k from the runs of ones in k (k odd)."""
    runs = []
    for b in range(k.bit_length()):
        if k >> b & 1:
            if runs and b == runs[-1][0] + runs[-1][1]:
                runs[-1] = (runs[-1][0], runs[-1][1] + 1)
            else:
                runs.append((b, 1))
    perm = []
    offset = 0
    for start, length in runs:
        while offset < start:
            perm.append(offset + 1)
            offset += 1
        perm.append(offset + length + 1)
        perm.extend(range(offset + 1, offset + length + 1))
        offset += length + 1
    return perm


def _hill_climb(perm, k):
    perm = list(perm)
    score = (abs(_contribution_sum(perm) - k), tuple(perm))
    n = len(perm)
    while True:
        best, best_score = perm, score
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                cand = list(perm)
                cand.insert(j, cand.pop(i))
                cand_score = (abs(_contribution_sum(cand) - k), tuple(cand))
                if cand_score < best_score:
                    best, best_score = cand, cand_score
        for i in range(n):
            for j in range(i + 1, n):
                cand = list(perm)
                cand[i], cand[j] = cand[j], cand[i]
                cand_score = (abs(_contribution_sum(cand) - k), tuple(cand))
                if cand_score < best_score:
                    best, best_score = cand, cand_score
        if best_score == score:
            return perm
        perm, score = best, best_score


def _candidate(n, k):
    starts = [_construction(k)]
    if n >= 6:
        # Patterned starts: a short head, even entries rising, odd
        # entries falling, the largest entry inserted at each position
        # and the second largest last.
        body = [2, 1, 3, 4]
        body += [v for v in range(6, n - 1, 2)]
        body += [v for v in range(n - 2, 4, -1) if v % 2 == 1]
        for pos in range(len(body) + 1):
            start = body[:pos] + [n] + body[pos:] + [n - 1]
            if sorted(start) == list(range(1, n + 1)):
                starts.append(start)
    best = None
    best_score = None
    for start in starts:
        if len(start) != n:
            continue
        perm = _hill_climb(start, k)
        score = (abs(_contribution_sum(perm) - k), tuple(perm))
        if best_score is None or score < best_score:
            best, best_score = perm, score
    return best


def _remaining_possible(n, used, maximum, remaining_total):
    """Necessary subset-sum condition for completing a prefix."""
    if remaining_total < 0:
        return False
    bits = 1
    mask = (1 << (remaining_total + 1)) - 1
    for v in range(1, n + 1):
        if used >> (v - 1) & 1:
            continue
        options = []
        if v > maximum:
            options.append(0)
        if v < n:
            low = (used & ((1 << (v - 1)) - 1)).bit_count()
            options.extend(1 << e for e in range(low, v))
        new_bits = 0
        for option in options:
            new_bits |= bits << option
        bits = new_bits & mask
        if not bits:
            return False
    return bool(bits >> remaining_total & 1)


def _prefix_state(prefix):
    used = 0
    maximum = 0
    total = 0
    for v in prefix:
        if v > maximum:
            maximum = v
        else:
            total += 1 << (used & ((1 << (v - 1)) - 1)).bit_count()
        used |= 1 << (v - 1)
    return used, maximum, total


def _proved_optimal(perm, k):
    n = len(perm)
    for i in range(n):
        used_before = set(perm[:i])
        for v in range(1, perm[i]):
            if v in used_before:
                continue
            used, maximum, total = _prefix_state(perm[:i] + [v])
            if _remaining_possible(n, used, maximum, k - total):
                return False
    return True


def _exact_search(n, k):
    """Lexicographically first permutation of 1..n with F = k."""
    dead = set()
    perm = []

    def dfs(used, maximum, total):
        if len(perm) == n:
            return total == k
        remaining_total = k - total
        if (used, remaining_total) in dead:
            return False
        if not _remaining_possible(n, used, maximum, remaining_total):
            dead.add((used, remaining_total))
            return False
        for v in range(1, n + 1):
            if used >> (v - 1) & 1:
                continue
            if v > maximum:
                contribution = 0
            else:
                contribution = 1 << (used & ((1 << (v - 1)) - 1)).bit_count()
            if contribution > remaining_total:
                continue
            perm.append(v)
            if dfs(used | (1 << (v - 1)), max(maximum, v),
                   total + contribution):
                return True
            perm.pop()
        dead.add((used, remaining_total))
        return False

    if not dfs(0, 0, 0):
        raise ValueError("no permutation with the required F value")
    return list(perm)


def solve(k=12**12):
    while k % 2 == 0:
        k //= 2
    n = 1
    while (1 << (n - 1)) - 1 < k:
        n += 1
    perm = _candidate(n, k)
    if perm is None or _contribution_sum(perm) != k \
            or not _proved_optimal(perm, k):
        perm = _exact_search(n, k)
    return _rank(perm)


if __name__ == "__main__":
    print(solve())

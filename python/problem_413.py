"""Problem 413: Counting one-child numbers below 10^19.
https://projecteuler.net/problem=413
Approach: For d coprime to 10, a substring of a d-digit number is divisible
by d exactly when two prefix values B_i = prefix_i * 10^{-i} mod d agree,
so we count walks visiting every residue once with one repeat, by subset
DP.  For other d, write d = d1*d2 with d1 coprime to 10 and d2 of the
form 2^a 5^b; substrings of length at least max(a,b) are handled through
the same prefix values plus the last max(a,b) digits, in a small-state DP.
"""
import numpy as np
from collections import defaultdict
from math import gcd

def _count_coprime(d):
    if d == 1:
        return 9
    size = 1 << d
    masks_by_pop = [[] for _ in range(d + 1)]
    for mask in range(size):
        masks_by_pop[bin(mask).count('1')].append(mask)
    masks_by_pop = [np.array(m, dtype=np.int64) for m in masks_by_pop]
    dp0 = np.zeros((size, d), dtype=np.float64)
    dp1 = np.zeros((size, d), dtype=np.float64)
    dp0[1, 0] = 1  # B_0 = 0 visited, no repeat yet
    for step in range(d):
        # Transition weights W[last][nxt] for digit number step+1.
        pow10 = pow(10, step + 1, d)
        W = np.zeros((d, d), dtype=np.float64)
        digits = range(1, 10) if step == 0 else range(10)
        inv_pow10 = pow(pow10, -1, d)
        for last in range(d):
            for dig in digits:
                nxt = (last + dig * inv_pow10) % d
                W[last, nxt] += 1
        masks0 = masks_by_pop[step + 1]
        masks1 = masks_by_pop[step] if step >= 1 else np.empty(0, dtype=np.int64)
        R0 = dp0[masks0] @ W
        R1 = dp1[masks1] @ W if masks1.size else None
        ndp0 = np.zeros_like(dp0)
        ndp1 = np.zeros_like(dp1)
        for nxt in range(d):
            bit = 1 << nxt
            valid = (masks0 & bit) == 0
            ndp0[masks0[valid] | bit, nxt] = R0[valid, nxt]
            valid = (masks0 & bit) != 0
            ndp1[masks0[valid], nxt] += R0[valid, nxt]
            if R1 is not None:
                valid = (masks1 & bit) == 0
                ndp1[masks1[valid] | bit, nxt] += R1[valid, nxt]
        dp0, dp1 = ndp0, ndp1
    return int(round(dp1[size - 1].sum()))

def _count_noncoprime(d):
    d1 = d
    a = b = 0
    while d1 % 2 == 0:
        d1 //= 2
        a += 1
    while d1 % 5 == 0:
        d1 //= 5
        b += 1
    d2 = d // d1
    K = max(a, b)
    inv10_powers = [1]
    if d1 > 1:
        inv10 = pow(10, -1, d1)
        for _ in range(d):
            inv10_powers.append(inv10_powers[-1] * inv10 % d1)
    # State: (B_cur, recent_B, recent_digits, old_counts, total)
    init = (0, (0,), (), tuple([0] * d1), 0)
    states = {init: 1}
    for pos in range(d):
        r = pos + 1
        new_states = defaultdict(int)
        digits = range(1, 10) if pos == 0 else range(10)
        for (B_cur, recent_B, recent_digits, old_counts, total), count in states.items():
            for x in digits:
                B_new = (B_cur + x * inv10_powers[r]) % d1 if d1 > 1 else 0
                add = 0
                # Substrings of length at least K ending at r.
                if r >= K:
                    suffix = recent_digits + (x,)
                    value = 0
                    for dig in suffix[-K:]:
                        value = value * 10 + dig
                    if value % d2 == 0:
                        cnt_old = old_counts[B_new]
                        if recent_B and recent_B[0] == B_new:
                            cnt_old += 1
                        add += cnt_old
                # Substrings of length < K ending at r, checked directly.
                digits_so_far = recent_digits + (x,)
                for length in range(1, min(K, r + 1)):
                    if length >= K:
                        continue
                    value = 0
                    for dig in digits_so_far[-length:]:
                        value = value * 10 + dig
                    if value % d == 0:
                        add += 1
                total_new = total + add
                if total_new >= 2:
                    continue
                # Age position r-K into old_counts.
                new_old = list(old_counts)
                if r - K >= 0 and recent_B:
                    aged = recent_B[0]
                    if new_old[aged] < 2:
                        new_old[aged] += 1
                if r >= K:
                    new_recent_B = recent_B[1:] + (B_new,)
                else:
                    new_recent_B = recent_B + (B_new,)
                if K > 1:
                    new_recent_digits = digits_so_far[-(K - 1):]
                else:
                    new_recent_digits = ()
                state = (B_new, new_recent_B, new_recent_digits,
                         tuple(new_old), total_new)
                new_states[state] += count
        states = new_states
    return sum(count for state, count in states.items() if state[4] == 1)

def count_d(d):
    if gcd(d, 10) == 1:
        return _count_coprime(d)
    return _count_noncoprime(d)

def solve(max_digits=19):
    return sum(count_d(d) for d in range(1, max_digits + 1))

if __name__ == "__main__":
    print(solve())

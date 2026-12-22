"""Problem 481: Expected number of dishes in an elimination cooking game with fourteen chefs.
https://projecteuler.net/problem=481
Approach: Dynamic programming over subsets of alive chefs; in each subset the first successful chef chooses an elimination target maximising their own win probability, and first-success probabilities are computed from the cyclic turn order.
"""
import numpy as np


def game(skills):
    n = len(skills)
    skills = np.array(skills, dtype=float)
    q = 1.0 - skills
    size = 1 << n
    W = np.zeros((size, n, n))
    E = np.zeros((size, n))
    members = [[i for i in range(n) if mask >> i & 1] for mask in range(size)]
    masks_by_size = sorted(range(size), key=lambda mask: len(members[mask]))
    for mask in masks_by_size:
        mem = members[mask]
        m = len(mem)
        if m == 0:
            continue
        if m == 1:
            W[mask, :, mem[0]] = 1.0
            continue
        V = np.empty((m, n))
        Enext = np.empty(m)
        for idx, j in enumerate(mem):
            best_value = -1.0
            best_next = None
            # Targets in order of increasing cyclic distance from j, so a
            # strict improvement test implements the tie-breaking rule.
            for d in range(1, n):
                target = (j + d) % n
                if not (mask >> target) & 1:
                    continue
                next_mask = mask ^ (1 << target)
                next_turn = next(
                    (j + dd) % n
                    for dd in range(1, n + 1)
                    if (next_mask >> ((j + dd) % n)) & 1
                )
                value = W[next_mask, next_turn, j]
                if value > best_value:
                    best_value = value
                    best_next = (next_mask, next_turn)
            next_mask, next_turn = best_next
            V[idx] = W[next_mask, next_turn]
            Enext[idx] = E[next_mask, next_turn]
        qm = q[mem]
        Q = np.prod(qm)
        pref_dup = np.empty(2 * m)
        pref_dup[0] = 1.0
        for i in range(1, 2 * m):
            pref_dup[i] = pref_dup[i - 1] * qm[(i - 1) % m]
        pos = np.arange(m)
        dist = (pos[None, :] - pos[:, None]) % m
        pref = pref_dup[pos[:, None] + dist] / pref_dup[pos][:, None]
        prob = pref * skills[mem][None, :] / (1.0 - Q)
        W[mask, mem] = prob @ V
        E[mask, mem] = pref.sum(axis=1) / (1.0 - Q) + prob @ Enext
    full = size - 1
    return W[full, 0], E[full, 0]


def expected(n):
    fib = [0, 1, 1]
    while len(fib) <= n + 1:
        fib.append(fib[-1] + fib[-2])
    skills = [fib[k] / fib[n + 1] for k in range(1, n + 1)]
    return game(skills)


def solve():
    _, e = expected(14)
    return f"{e:.8f}"


if __name__ == "__main__":
    print(solve())

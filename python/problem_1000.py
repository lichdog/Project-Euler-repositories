"""Problem 1000: Combine three subproblem values through a triple-product recurrence.
Approach: I is obtained from the per-bit discrepancy lower bound, attained by a seeded local search; X by DP over directed edges in decreasing xor-square weight; C by a digit DP for triples a>b xor c, b>c xor a, c>a xor b.  The meta recurrence is then iterated modulo 10^9+7.
Answer: 891213201
Link: https://projecteuler.net/problem=1000
"""
import random

MOD = 10**9 + 7

def solve_I(n):
    bits = n.bit_length()
    counts = [sum(1 for x in range(1, n + 1) if x >> k & 1) for k in range(bits)]
    # contribution if discrepancy d_k were 0; subtract 2^k d_k^2/4
    base = sum((1 << k) * counts[k] * counts[k] for k in range(bits)) // 4
    lower_cost = sum((1 << k) * (counts[k] & 1) for k in range(bits))
    # local search for a partition attaining d_k = counts[k] mod 2 in absolute value
    rng = random.Random(1)
    in_a = [False] + [rng.random() < 0.5 for _ in range(n)]
    # x_k = number in A with bit k; d_k = 2x_k-counts[k]
    x = [0] * bits
    for v in range(1, n + 1):
        if in_a[v]:
            for k in range(bits):
                if v >> k & 1:
                    x[k] += 1
    def cost():
        return sum((1 << k) * (2 * x[k] - counts[k]) ** 2 for k in range(bits))
    cur = cost()
    while cur > lower_cost:
        v = rng.randint(1, n)
        delta = 0
        step = -1 if in_a[v] else 1
        for k in range(bits):
            if v >> k & 1:
                d = 2 * x[k] - counts[k]
                delta += (1 << k) * ((d + 2 * step) ** 2 - d * d)
        if delta <= 0 or rng.random() < 0.001:
            in_a[v] = not in_a[v]
            for k in range(bits):
                if v >> k & 1:
                    x[k] += step
            cur += delta
    return base - cur // 4

def solve_X(n):
    squares = [i * i for i in range(n + 1)]
    max_w = 1
    while max_w <= squares[n]:
        max_w <<= 1
    buckets = [[] for _ in range(max_w)]
    for a in range(1, n + 1):
        sa = squares[a]
        row = buckets
        for b in range(1, n + 1):
            if a != b:
                row[sa ^ squares[b]].append((a, b))
    best = [0] * (n + 1)
    for w in range(max_w - 1, 0, -1):
        edges = buckets[w]
        if not edges:
            continue
        updates = []
        for a, b in edges:
            cand = w + best[b]
            if cand > best[a]:
                updates.append((a, cand))
        for a, cand in updates:
            if cand > best[a]:
                best[a] = cand
    return max(best)

def solve_C(n):
    # digit DP over bits, flags: greater[3] for a>b^c etc, tight[3] for a,b,c<n
    max_bit = n.bit_length()
    # state dict keyed by (g0,g1,g2,t0,t1,t2)
    dp = {(0, 0, 0, 1, 1, 1): 1}
    for bit in range(max_bit - 1, -1, -1):
        nb = (n >> bit) & 1
        ndp = {}
        for (g0, g1, g2, t0, t1, t2), cnt in dp.items():
            for a in (0, 1):
                if t0 and a > nb:
                    continue
                for b in (0, 1):
                    if t1 and b > nb:
                        continue
                    for c in (0, 1):
                        if t2 and c > nb:
                            continue
                        ng0 = g0 or (a > (b ^ c))
                        # if not already greater, need a == b^c so far to stay equal;
                        # encode dead states by skipping when a < b^c and not greater
                        if not g0 and a < (b ^ c):
                            continue
                        if not g1 and b < (c ^ a):
                            continue
                        if not g2 and c < (a ^ b):
                            continue
                        ng1 = g1 or (b > (c ^ a))
                        ng2 = g2 or (c > (a ^ b))
                        key = (ng0, ng1, ng2,
                               t0 and a == nb, t1 and b == nb, t2 and c == nb)
                        ndp[key] = ndp.get(key, 0) + cnt
        dp = ndp
    total = 0
    for (g0, g1, g2, t0, t1, t2), cnt in dp.items():
        if g0 and g1 and g2 and not (t0 or t1 or t2):
            total += cnt
    return total

def solve():
    m = [solve_I(1000) % MOD, solve_X(1000) % MOD, solve_C(1000) % MOD]
    for _ in range(3, 1001):
        m.append(m[-1] * m[-2] % MOD * m[-3] % MOD)
    return m[1000]

if __name__ == "__main__":
    print(solve())

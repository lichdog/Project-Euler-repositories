"""
Project Euler 771: Pseudo-Geometric Sequences
https://projecteuler.net/problem=771

Count strictly increasing integer sequences of length at least 5,
with terms at most 10^18, in which consecutive triples are nearly
geometric: |a_i^2 - a_{i-1} a_{i+1}| <= 2.  Answer modulo
1,000,000,007.

Approach: every such sequence lies in a maximal chain obtained by
extending it in both directions while the condition holds.  The
chains fall into three kinds.  First, the chain of consecutive
integers contributes (N-4)(N-3)/2 sequences.  Second, exact
geometric sequences with reduced ratio p/q and length M >= 5
contribute sum_{M>=5} sum_p phi(p) floor(N / p^(M-1)).  Third, every
remaining maximal chain of length at least 5 starts with a_0 = 1
and a_1 = b <= N^(1/4) + 2: the ratios must grow fast enough that
the chain is short unless it is one of the first two kinds, and
running the recurrence backwards then reaches 1.  These chains are
enumerated by depth-first search over the choices
z = (y^2 + k)/x for k in {-2, ..., 2}, discarding the consecutive
chain once it reaches a consecutive pair (y, y+1) with y >= 4 and
discarding purely geometric chains.  A remaining chain of length M
contains (M-4)(M-3)/2 subsequences of length at least 5, minus the
exact geometric subsequences already counted in the second part,
which are detected as runs of zeros among the values
k_i = a_i a_{i+2} - a_{i+1}^2.  This gives G(6) = 4, G(10) = 26,
G(100) = 4710 and G(1000) = 496805.

Answer: 398803409
"""

MOD = 1_000_000_007


def count_sequences(n: int) -> int:
    total = (n - 4) * (n - 3) // 2 if n >= 4 else 0

    # Exact geometric sequences.
    limit = int(n**0.25) + 3
    phi = list(range(limit + 1))
    for i in range(2, limit + 1):
        if phi[i] == i:
            for j in range(i, limit + 1, i):
                phi[j] -= phi[j] // i
    p = 2
    while p**4 <= n:
        power = p**4
        while power <= n:
            total += phi[p] * (n // power)
            if power > n // p:
                break
            power *= p
        p += 1

    # Remaining maximal chains, starting with 1, b.
    b_max = int(n**0.25) + 2
    for b in range(2, b_max + 1):
        if b > n:
            continue
        stack = [([1, b], [])]
        while stack:
            seq, ks = stack.pop()
            x, y = seq[-2], seq[-1]
            extended = False
            for k in range(-2, 3):
                numerator = y * y + k
                if numerator % x != 0:
                    continue
                z = numerator // x
                if z <= y or z > n:
                    continue
                extended = True
                if z == y + 1 and y >= 4:
                    continue  # the consecutive-integer chain
                stack.append((seq + [z], ks + [k]))
            if extended:
                continue
            length = len(seq)
            if length < 5 or all(k == 0 for k in ks):
                continue
            total += (length - 4) * (length - 3) // 2
            # Subtract exact geometric subsequences (zero runs in ks).
            run = 0
            for k in ks + [1]:
                if k == 0:
                    run += 1
                else:
                    if run >= 3:
                        total -= (run - 2) * (run - 1) // 2
                    run = 0
    return total


def solve() -> int:
    answer = count_sequences(10**18) % MOD
    print(answer)
    return answer


if __name__ == "__main__":
    solve()

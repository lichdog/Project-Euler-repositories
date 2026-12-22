"""Problem 202: Count laser paths entering and leaving the same vertex of a mirrored equilateral triangle after 12017639147 bounces.
Approach: Unfolding the reflections turns a path into a straight line in the triangular lattice; with N = (bounces + 3) / 2 the paths correspond to 1 <= x < N with gcd(x, N) = 1 and x congruent to 2N modulo 3, counted by inclusion-exclusion over the prime factors of N.
Answer: 1209002624
"""
def solve():
    n = (12017639147 + 3) // 2
    residue = (2 * n) % 3
    factors = []
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            factors.append(d)
            while m % d == 0:
                m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        factors.append(m)
    total = 0
    for mask in range(1 << len(factors)):
        div = 1
        bits = 0
        for i, p in enumerate(factors):
            if mask >> i & 1:
                div *= p
                bits += 1
        # Count x = div * t < n with x % 3 == residue.
        t_max = (n - 1) // div
        if div % 3 == 0:
            count = t_max if residue == 0 else 0
        else:
            t0 = (residue * pow(div, -1, 3)) % 3
            if t0 == 0:
                count = t_max // 3
            else:
                count = (t_max - t0) // 3 + 1 if t0 <= t_max else 0
        total += -count if bits % 2 else count
    return total
if __name__ == "__main__":
    print(solve())

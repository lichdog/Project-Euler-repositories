"""Problem 228: Count the sides of the Minkowski sum of regular polygons with 1864 to 1909 sides.
Approach: Sides of a Minkowski sum correspond to distinct outward normal directions of the summands. Here those directions are the fractions k/n of a turn, so a reduced direction with denominator d occurs exactly when d divides some n in the range; sum Euler's totient over all such d.
Answer: 86226
"""
def solve():
    lo, hi = 1864, 1909
    denominators = set()
    for n in range(lo, hi + 1):
        d = 1
        while d * d <= n:
            if n % d == 0:
                denominators.add(d)
                denominators.add(n // d)
            d += 1
    # Totients up to hi by sieve.
    phi = list(range(hi + 1))
    for p in range(2, hi + 1):
        if phi[p] == p:
            for multiple in range(p, hi + 1, p):
                phi[multiple] -= phi[multiple] // p
    return sum(phi[d] for d in denominators)

if __name__ == "__main__":
    print(solve())

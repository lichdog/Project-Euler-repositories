"""Problem 321: Sum of the first forty n for which the counter-swapping optimum M(n) is triangular. https://projecteuler.net/problem=321
Approach: Each red-blue pair must cross by a hop, giving n^2 hops, and total displacement then forces 2n slides, so M(n) = n^2+2n.  Setting this equal to a triangular number leads to u^2-8v^2=-7 with v=n+1, whose solutions form two orbits under multiplication by 3+sqrt(8), each satisfying v' = 6v - v_prev.
Answer: 2470433131948040
"""
def solve():
    # Two orbits of v = n+1, starting from n = 1 and n = 3.
    orbits = [[2, 11], [4, 23]]
    for orbit in orbits:
        while len(orbit) < 25:
            orbit.append(6 * orbit[-1] - orbit[-2])
    values = sorted(v - 1 for orbit in orbits for v in orbit)
    return sum(values[:40])

if __name__ == "__main__":
    print(solve())

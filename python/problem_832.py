"""Sum of the numbers written by a greedy xor mex process.

https://projecteuler.net/problem=832

The process fills complete blocks [4^k, 4^(k+1)): before such a block the
numbers below 4^k are exactly those used, and inside the block the triples
are, for x = 0..4^k-1 with A = 4^k,
    (A + x, 2A + Phi(x), 3A + Psi(x)),
where Phi and Psi apply the digit maps 0,1,2,3 -> 0,2,3,1 and
0,1,2,3 -> 0,3,1,2 to the base-4 digits of x.  This is forced greedily
digit block by digit block.  A partial block therefore only needs the sums
of Phi(x) and Psi(x) over x < r, which are counted digit position by digit
position.

Answer: 552839586
"""
MOD = 1_000_000_007
PHI = (0, 2, 3, 1)
PSI = (0, 3, 1, 2)


def digit_map_sum(r, digit_map):
    """Sum of the digitwise base-4 map applied to x, for 0 <= x < r."""
    total = 0
    place = 1
    while place <= r:
        cycle = 4 * place
        full, rem = divmod(r, cycle)
        for d in range(4):
            count = full * place + min(max(rem - d * place, 0), place)
            total += place * digit_map[d] * count
        place *= 4
    return total


def m_value(n):
    # Largest block start A = 4^k with (A-1)/3 <= n.
    a = 1
    while (4 * a - 1) // 3 <= n:
        a *= 4
    r = n - (a - 1) // 3
    total = a * (a - 1) // 2
    total += r * a + r * (r - 1) // 2
    total += 2 * r * a + digit_map_sum(r, PHI)
    total += 3 * r * a + digit_map_sum(r, PSI)
    return total


def solve():
    assert m_value(10) == 642
    assert m_value(1000) == 5432148
    ans = m_value(10 ** 18) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Problem 685: Sum over n up to 10000 of the n^4-th number with digit sum n^3, modulo 1e9+7.
https://projecteuler.net/problem=685
Approach: Write a number of length ell through its digit deficits
b_i = 9 - a_i, which sum to D = 9*ell - s for digit sum s.  Since s = n^3
is 0 or +-1 modulo 9, the shortest length has D in {0, 1, 8}; for n >= 3
the required rank n^4 either lies in that length (D = 8, whose count is
enormous) or in the next length (D = 9 or 10), so always D <= 10 while ell
can be about n^3/9.  Ascending numeric order is descending lexicographic
order of the deficits (with b_1 <= 8 and other b_i <= 9), so the deficits
are constructed from the rank: the first is chosen by counting completions
with stars and bars, and later stretches of zero deficits are skipped in
bulk, since skipping t zero positions with remaining deficit d and R
positions left removes C(R+d-1, d) - C(R-t+d-1, d) from the rank (with a
small correction when d = 10, where a single deficit of 10 is forbidden).
Only the at most 10 nonzero deficits are found; the value modulo 1e9+7 is
then (10^ell - 1) - sum_i b_i * 10^(ell-i).
"""

MOD = 1_000_000_007
CAP = 4 * 10 ** 18  # above every rank that occurs (n^4 <= 10^16)


def comb_cap(n, k, cap=CAP):
    """Binomial coefficient C(n, k), stopped early once it exceeds cap."""
    if k < 0 or n < k or n < 0:
        return 0
    k = min(k, n - k)
    result = 1
    for i in range(1, k + 1):
        result = result * (n - k + i) // i
        if result > cap:
            return cap + 1
    return result


def completions(positions, deficit):
    """Ways to distribute `deficit` over `positions` deficits, each at most
    9.  Only called with deficit <= 10, so the cap excludes just the
    distributions putting all 10 in one position."""
    if positions == 0:
        return 1 if deficit == 0 else 0
    ways = comb_cap(positions + deficit - 1, deficit)
    if deficit == 10:
        ways -= positions
    return ways


def construct_deficits(length, deficit, rank):
    """Nonzero deficits {position: value} of the rank-th (1-indexed)
    deficit sequence of the given length and total, in descending
    lexicographic order, with first deficit at most 8."""
    positions = {}
    remaining = length
    d = deficit
    r = rank

    # First position, deficit at most 8 so the leading digit is nonzero.
    for x in range(min(8, d), -1, -1):
        block = completions(remaining - 1, d - x)
        if r > block:
            r -= block
        else:
            if x:
                positions[1] = x
            d -= x
            remaining -= 1
            break
    index = 2  # next position to fill; `remaining` positions from here

    while d > 0:
        if remaining == 1:
            positions[index] = positions.get(index, 0) + d
            break
        if d == 1:
            # The single remaining deficit unit sits r-1 places ahead.
            positions[index + r - 1] = positions.get(index + r - 1, 0) + 1
            break

        def skip_cost(count):
            """Rank removed by forcing the next `count` deficits to be 0."""
            cost = (comb_cap(remaining + d - 1, d, cap=10 ** 30)
                    - comb_cap(remaining - count + d - 1, d, cap=10 ** 30))
            if d == 10:
                cost -= count
            return cost

        if skip_cost(1) < r:
            # Skip as many zero positions as the rank allows.
            low, high = 1, remaining - 1
            while low < high:
                mid = (low + high + 1) // 2
                if skip_cost(mid) < r:
                    low = mid
                else:
                    high = mid - 1
            r -= skip_cost(low)
            index += low
            remaining -= low

        # Now the deficit here is positive; choose it, largest first.
        for x in range(min(9, d), 0, -1):
            block = completions(remaining - 1, d - x)
            if r > block:
                r -= block
            else:
                positions[index] = positions.get(index, 0) + x
                d -= x
                index += 1
                remaining -= 1
                break
    return positions


def term_mod(n):
    """f(n^3, n^4) modulo MOD."""
    if n < 3:
        # Tiny cases by direct search.
        s, m = n ** 3, n ** 4
        value = 0
        while m:
            value += 1
            if sum(map(int, str(value))) == s:
                m -= 1
        return value % MOD

    s, m = n ** 3, n ** 4
    length = (s + 8) // 9
    deficit = 9 * length - s  # 0, 1 or 8, as s is a cube
    if deficit == 0:
        # Only the all-9s number has the shortest length.
        length += 1
        deficit = 9
        rank = m - 1
    elif deficit == 1 and m > length:
        # The shortest length holds `length` numbers (one deficit unit).
        rank = m - length
        length += 1
        deficit = 10
    else:
        rank = m

    deficits = construct_deficits(length, deficit, rank)
    value = (pow(10, length, MOD) - 1) % MOD
    for position, b in deficits.items():
        value = (value - b * pow(10, length - position, MOD)) % MOD
    return value


def solve(k=10000):
    return sum(term_mod(n) for n in range(1, k + 1)) % MOD


if __name__ == "__main__":
    print(solve())

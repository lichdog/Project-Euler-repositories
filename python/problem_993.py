"""Problem 993: Final beaver position BB(10^18) in the banana game.
Approach: With unlimited carried bananas, let F(t) be the beaver position at
the first empty-pair event with at least t bananas on the line; then
BB(N) = F(N-2), since the finite game stops exactly at the first such event
with fewer than 3 bananas carried. Simulating the unlimited game shows
F(t+71) = F(t) + 118 for t >= 512, and the code certifies this rather than
assuming it: at the first empty-pair events with 512 and 583 bananas on the
line the positions differ by 118, the configurations agree (shifted by 118)
at every position >= 673, and during the intervening steps the beaver never
goes below position 720, so it only reads/writes positions >= 719. Hence
the next 4168 steps are an exact translate of the previous ones, and by
induction every later block of steps repeats translated by 118 with 71 more
bananas on the line, giving the affine law for F. BB(1000) = 1499 is checked
both by direct simulation and by the formula.
Answer: 1661971830985915304
Link: https://projecteuler.net/problem=993
"""


def _step(cnt, x):
    """One unlimited-carry step; cnt is the set of occupied positions.

    Returns (new_x, delta_on_line, was_empty_pair). Occupancy is a set
    because the drop rule is only reached when x and x+1 are empty, and
    the simulation asserts x-1 is empty then too, so no position ever
    holds more than one banana along the simulated trajectory (and, by
    the translation certificate, along all later repetitions).
    """
    a = x in cnt
    b = (x + 1) in cnt
    if a and b:
        cnt.remove(x + 1)
        return x - 1, -1, False
    if a:
        cnt.remove(x)
        return x + 2, -1, False
    if b:
        cnt.remove(x + 1)
        cnt.add(x)
        return x + 2, 0, False
    assert (x - 1) not in cnt
    cnt.update((x - 1, x, x + 1))
    return x - 2, 3, True


def _universal():
    """Simulate with unlimited bananas.

    Returns (F, snap1, snap2, min_x_between) where F[t] is the position at
    the first empty-pair event with at least t bananas on the line (for
    t <= 583), snap1/snap2 are (x, L, occupied set) at the first such
    events for t = 512 and t = 583, and min_x_between is the smallest
    beaver position during the steps from snap1 up to snap2.
    """
    cnt = set()
    x = 0
    on_line = 0
    max_seen = -1
    first_pos = {}
    snap1 = snap2 = None
    min_x = None
    while snap2 is None:
        if snap1 is not None:
            min_x = x if min_x is None else min(min_x, x)
        a = x in cnt
        b = (x + 1) in cnt
        if not a and not b:
            # Empty-pair event, before dropping.
            if on_line > max_seen:
                for t in range(max_seen + 1, on_line + 1):
                    first_pos[t] = x
                max_seen = on_line
            if snap1 is None and on_line >= 512:
                snap1 = (x, on_line, set(cnt))
                min_x = x
            elif snap1 is not None and on_line >= 583:
                snap2 = (x, on_line, set(cnt))
                break
        x, delta, _ = _step(cnt, x)
        on_line += delta
    return first_pos, snap1, snap2, min_x


def _direct(N):
    """Finite game simulation, for verification at small N."""
    cnt = set()
    x = 0
    carry = N
    while True:
        a = x in cnt
        b = (x + 1) in cnt
        if a and b:
            cnt.remove(x + 1)
            carry += 1
            x -= 1
        elif a:
            cnt.remove(x)
            carry += 1
            x += 2
        elif b:
            cnt.remove(x + 1)
            cnt.add(x)
            x += 2
        elif carry >= 3:
            assert (x - 1) not in cnt
            cnt.update((x - 1, x, x + 1))
            carry -= 3
            x -= 2
        else:
            return x


def solve():
    first_pos, snap1, snap2, min_x = _universal()
    x1, l1, cnt1 = snap1
    x2, l2, cnt2 = snap2
    assert (l1, l2) == (512, 583)
    assert x2 - x1 == 118 and l2 - l1 == 71
    # Translation certificate: configurations agree shifted by 118 at all
    # positions >= agree_from, and the beaver stayed at x >= min_x during
    # the block, reading x, x+1 and writing at worst x-1 >= min_x-1.
    lo = min(min(cnt1), min(cnt2) - 118) - 5
    hi = max(max(cnt1), max(cnt2) - 118) + 5
    diffs = [p for p in range(lo, hi + 1) if (p in cnt1) != ((p + 118) in cnt2)]
    agree_from = max(diffs) + 1
    assert agree_from <= min_x - 1, (agree_from, min_x)

    def bb(n):
        if n < 2:
            return 0
        t = n - 2
        if t < 512:
            return first_pos[t]
        t0 = 512 + (t - 512) % 71
        return first_pos[t0] + 118 * ((t - t0) // 71)

    for n in range(0, 201):
        assert bb(n) == _direct(n), n
    assert _direct(1000) == 1499
    assert bb(1000) == 1499
    return bb(10 ** 18)


if __name__ == "__main__":
    print(solve())

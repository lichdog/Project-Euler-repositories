"""Problem 905: Turns until an epistemologist knows their hat number when one number is the sum of the other two.
Approach: Let D(T) be the death round of a triple. The sum-holder's alternative triple replaces the sum by the difference of the other two, giving a subtractive Euclidean algorithm; the other two alternatives never give an earlier round (checked against the resulting invariant). Phases of repeated subtraction are folded backwards with function composition on residues mod 3, so huge hat numbers are handled in Euclidean-algorithm time.
Answer: 70228218
Link: https://projecteuler.net/problem=905
"""


def _step_delta(player):
    target = (player + 1) % 3
    return tuple(((target - r) % 3) or 3 for r in range(3))


def _compose(f, g):
    """Function applying f then g; each is a delta tuple indexed by d mod 3."""
    return tuple(f[r] + g[(r + f[r]) % 3] for r in range(3))


def _apply_alternating(d, first, second, steps):
    """Apply `steps` next-occurrence steps alternating first, second, ..."""
    if steps == 0:
        return d
    pair = _compose(_step_delta(first), _step_delta(second))
    # exponentiate pair by squaring (function composition)
    result = (0, 0, 0)  # identity
    base = pair
    k = steps // 2
    while k:
        if k & 1:
            result = _compose(result, base)
        base = _compose(base, base)
        k >>= 1
    d = d + result[d % 3]
    if steps % 2:
        delta = _step_delta(first)
        d = d + delta[d % 3]
    return d


def turns(triple):
    t = list(triple)
    phases = []  # (S player, Y player, number of subtraction steps)
    while True:
        s = t.index(max(t))
        others = [i for i in range(3) if i != s]
        x, y = others
        if t[x] > t[y]:
            x, y = y, x
        u, v = t[x], t[y]
        if u == v:
            base_player = s
            break
        q, r = divmod(v, u)
        steps = q - 1 if r == 0 else q
        phases.append((s, y, steps))
        # State after `steps` subtractions: x keeps u; s and y hold
        # v-(steps-1)u and v-steps*u in alternating order.
        if steps == 0:
            # v == u handled above; q>=1 and r==0 with q==1 means u==v.
            base_player = s
            break
        big = v - (steps - 1) * u
        small = v - steps * u
        if steps % 2 == 1:
            t[s], t[y] = small, big
        else:
            t[s], t[y] = big, small
        t[x] = u
    d = base_player + 1
    for s, y, steps in reversed(phases):
        # Reverse order of players in this phase: step i (0-based) was
        # played by s if i even, y if i odd; folding backwards starts
        # with i = steps-1.
        if steps == 0:
            continue
        first = s if (steps - 1) % 2 == 0 else y
        second = y if first == s else s
        d = _apply_alternating(d, first, second, steps)
    return d


def solve():
    total = 0
    for a in range(1, 8):
        for b in range(1, 20):
            x = a ** b
            y = b ** a
            total += turns((x, y, x + y))
    return total


if __name__ == "__main__":
    print(solve())

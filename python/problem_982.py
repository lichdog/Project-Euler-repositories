"""Problem 982: Expected payment at a Nash equilibrium of the three-dice reveal-and-choose game, to six decimal places.
Approach: Bob's decision depends only on the revealed pair (take the larger revealed die or the hidden one), so his optimal guarantee is a small linear program over the 21 revealed pairs. The LP optimum is rationalised and certified exactly: Bob's strategy guarantees the value against every Alice choice, and the dual variables give an Alice strategy guaranteeing the same value against every Bob choice.
Answer: 4.381944
Link: https://projecteuler.net/problem=982
"""
import itertools
import math
from collections import Counter
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog

def game_value(nd):
    rolls = list(itertools.combinations_with_replacement(range(1, 7), nd))
    weights = []
    for t in rolls:
        w = math.factorial(nd)
        for c in Counter(t).values():
            w //= math.factorial(c)
        weights.append(Fraction(w, 6 ** nd))
    revealed = sorted({tuple(sorted(t[:i] + t[i + 1:])) for t in rolls for i in range(nd)})
    r_index = {r: i for i, r in enumerate(revealed)}
    # Constraints: for each roll and each die Alice might hide,
    # t_roll <= r + q_revealed * (hidden - r), where r = max(revealed).
    cons = []
    for ti, t in enumerate(rolls):
        seen = set()
        for i in range(nd):
            hidden = t[i]
            rev = tuple(sorted(t[:i] + t[i + 1:]))
            if (hidden, rev) in seen:
                continue
            seen.add((hidden, rev))
            cons.append((ti, hidden, rev, max(rev)))
    nv = len(revealed) + len(rolls)
    c = np.zeros(nv)
    c[len(revealed):] = [-float(w) for w in weights]
    a_ub = np.zeros((len(cons), nv))
    b_ub = np.zeros(len(cons))
    for row, (ti, hidden, rev, r) in enumerate(cons):
        a_ub[row, len(revealed) + ti] = 1
        a_ub[row, r_index[rev]] = -(hidden - r)
        b_ub[row] = r
    res = linprog(c, A_ub=a_ub, b_ub=b_ub,
                  bounds=[(0, 1)] * len(revealed) + [(None, None)] * len(rolls),
                  method="highs")
    assert res.success
    # Rationalise Bob's strategy and compute his exact guarantee.
    q = [Fraction(float(v)).limit_denominator(1000) for v in res.x[:len(revealed)]]
    bob_value = sum(
        weights[ti] * min(q[r_index[rev]] * hidden + (1 - q[r_index[rev]]) * r
                          for (tj, hidden, rev, r) in cons if tj == ti)
        for ti in range(len(rolls))
    )
    # Rationalise the dual variables; they define Alice's strategy
    # (hide-choice probabilities y / weight(roll)) and an exact upper bound.
    y = [Fraction(float(-m)).limit_denominator(10000) for m in res.ineqlin.marginals]
    for ti in range(len(rolls)):
        assert sum(y[row] for row, con in enumerate(cons) if con[0] == ti) == weights[ti]
    constant = sum(y[row] * con[3] for row, con in enumerate(cons))
    coeff = [Fraction(0)] * len(revealed)
    for row, (ti, hidden, rev, r) in enumerate(cons):
        coeff[r_index[rev]] += y[row] * (hidden - r)
    alice_value = constant + sum(max(Fraction(0), v) for v in coeff)
    assert alice_value == bob_value, (alice_value, bob_value)
    return bob_value

def solve():
    assert game_value(2) == Fraction(145, 36)
    value = game_value(3)
    assert value == Fraction(631, 144)
    return f"{float(value):.6f}"

if __name__ == "__main__":
    print(solve())

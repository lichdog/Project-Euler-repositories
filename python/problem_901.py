"""Problem 901: Minimal expected time to find exponentially distributed groundwater by repeated drilling.
Approach: For depths d_i with gaps g_i, expected cost is sum d_i exp(-d_{i-1}); stationarity gives d_{i+1}=exp(g_i). The optimal first gap is the critical value separating gap sequences that collapse from those that explode, found by high-precision bisection, and the cost is summed along the critical sequence.
Answer: 2.364497769
Link: https://projecteuler.net/problem=901
"""
from mpmath import mp, mpf, exp

mp.dps = 60


def _gap_sequence(g1, steps=80):
    """Return (feasible, depths) for the stationary sequence starting with gap g1.

    Feasible means the gaps keep increasing for `steps` steps (the critical
    sequence does so indefinitely, with gaps growing roughly like log i);
    infeasible sequences eventually produce a non-positive next gap, while
    supercritical sequences explode doubly exponentially, which we also
    treat as feasible for the bisection.
    """
    depths = []
    d = mpf(0)
    g = g1
    for _ in range(steps):
        d = d + g
        depths.append(d)
        if d > 200:
            return True, depths
        ng = exp(g) - d
        if ng <= 0:
            return False, depths
        g = ng
    return True, depths


def solve():
    lo = mpf("0.7")   # infeasible: gaps collapse
    hi = mpf("0.8")   # feasible: gaps explode
    assert not _gap_sequence(lo)[0]
    assert _gap_sequence(hi)[0]
    for _ in range(90):
        mid = (lo + hi) / 2
        if _gap_sequence(mid)[0]:
            hi = mid
        else:
            lo = mid
    # Cost along the critical (hi-side) sequence; tail beyond depth 60 is
    # below exp(-60) in probability and negligible at 60-digit precision.
    _, depths = _gap_sequence(hi, steps=200)
    total = mpf(0)
    prev = mpf(0)
    for d in depths:
        total += d * exp(-prev)
        prev = d
        if prev > 80:
            break
    return f"{float(total):.9f}"


if __name__ == "__main__":
    print(solve())

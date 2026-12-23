"""Problem 985: Smallest perimeter of an integer-sided triangle whose iterated inscribed reflection triangle exists for 20 steps but not 21.
Approach: The inscribed triangle is the orthic triangle, existing exactly for acute triangles; its angles are pi-2A, pi-2B, pi-2C, so angle deviations from pi/3 multiply by -2 each step. Twenty steps force the angles within about 2e-6 radians of pi/3, which forces the side lengths to differ by at most 1 and leaves only two isosceles patterns to check; the cheaper pattern is (n,n,n+1) with minimal feasible n found by binary search at 50-digit precision.
Answer: 1734334
Link: https://projecteuler.net/problem=985
"""
from mpmath import mp, mpf, pi, acos, sin

mp.dps = 50

def angles(sides):
    a, b, c = [mpf(s) for s in sides]
    return [
        acos((b * b + c * c - a * a) / (2 * b * c)),
        acos((a * a + c * c - b * b) / (2 * a * c)),
        acos((a * a + b * b - c * c) / (2 * a * b)),
    ]

def lifespan(sides):
    """Largest k such that T_k exists (T_0 is the given triangle)."""
    angs = angles(sides)
    k = 0
    while all(a < pi / 2 for a in angs):
        angs = [pi - 2 * a for a in angs]
        k += 1
        if k > 100:
            break
    return k

def solve():
    # Examples from the statement.
    assert lifespan((8, 9, 10)) == 2
    assert lifespan((3, 3, 4)) == 2

    # T_0..T_19 acute iff every angle deviation delta from pi/3 satisfies
    # -eta < delta < 2*eta with eta = pi/(6*2^19) (deviations multiply
    # by -2 each step; the binding constraints are at steps 18 and 19).
    eta = pi / (6 * 2 ** 19)

    # Pattern (n, n, n+1): largest angle opposite n+1, deviation delta,
    # other deviations -delta/2.  Feasibility is delta < 2*eta.
    def delta_long(n):
        return acos((2 * mpf(n) ** 2 - mpf(n + 1) ** 2) / (2 * mpf(n) ** 2)) - pi / 3

    lo, hi = 1, 2_000_000
    while lo < hi:
        mid = (lo + hi) // 2
        if delta_long(mid) < 2 * eta:
            hi = mid
        else:
            lo = mid + 1
    n = lo
    perimeter = 3 * n + 1
    assert delta_long(n) < 2 * eta <= delta_long(n - 1)
    # T_20 not acute: delta >= pi/(6*2^20) = eta/2.
    assert delta_long(n) >= eta / 2
    assert lifespan((n, n, n + 1)) == 20

    # Minimality.  Angle bounds give side ratio
    # max/min = sin(max angle)/sin(min angle)
    #         < sin(pi/3+2eta)/sin(pi/3-eta) =: R.
    ratio = sin(pi / 3 + 2 * eta) / sin(pi / 3 - eta)
    # If sides differ by >= 2, min side m satisfies (m+2)/m < R,
    # so perimeter > 3m > 6/(R-1), far above the candidate.
    assert 6 / (ratio - 1) > perimeter
    # Remaining non-equilateral case: sides differ by exactly 1.
    # Pattern (n, n+1, n+1): smallest angle opposite n; its deviation
    # increases to 0 with n.  Perimeter <= candidate forces
    # n <= (perimeter-2)//3, and even there the deviation is < -eta.
    def delta_short(m):
        return acos((2 * mpf(m + 1) ** 2 - mpf(m) ** 2) / (2 * mpf(m + 1) ** 2)) - pi / 3

    m_max = (perimeter - 2) // 3
    assert delta_short(m_max) < -eta
    # Equilateral triangles iterate forever, so they are excluded.
    return perimeter

if __name__ == "__main__":
    print(solve())

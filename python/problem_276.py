"""Problem 276: Count primitive integer-sided triangles with perimeter at most ten million.
Approach: Alcuin's formula summed in closed form counts all triangles up to a perimeter; scaling by the gcd gives a divisor-sum relation, inverted over the distinct quotients of 10^7.
Answer: 5777137137739632912
"""

def _correction_prefix():
    # For perimeter p, the triangle count is floor((x^2+24)/48) with
    # x = p (p even) or p+3 (p odd).  The defect from x^2/48 is periodic.
    pref = [0]
    for p in range(1, 49):
        x = p if p % 2 == 0 else p + 3
        pref.append(pref[-1] + 48 * ((x * x + 24) // 48) - x * x)
    return pref

_PREF = _correction_prefix()

def _all_triangles(n):
    def sumsq(m):
        return m * (m + 1) * (2 * m + 1) // 6
    e, o = n // 2, (n + 1) // 2
    # x values are 2k for even perimeters and 2k+2 for odd ones.
    sx2 = 4 * sumsq(e) + 4 * (sumsq(o + 1) - 1)
    sc = (n // 48) * _PREF[48] + _PREF[n % 48]
    return (sx2 + sc) // 48

def solve():
    n = 10 ** 7
    vals = set()
    i = 1
    while i <= n:
        q = n // i
        vals.add(q)
        i = n // q + 1
    prim = {}
    for v in sorted(vals):
        total = _all_triangles(v)
        lo = 2
        while lo <= v:
            q = v // lo
            hi = v // q
            total -= (hi - lo + 1) * prim[q]
            lo = hi + 1
        prim[v] = total
    return prim[n]

if __name__ == "__main__":
    print(solve())

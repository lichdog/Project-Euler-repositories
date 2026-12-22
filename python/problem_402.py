"""Problem 402: Sum of S(F_k) over a huge range of Fibonacci indices, last 9 digits.
https://projecteuler.net/problem=402
Approach: M(a,b,c) divides 24 and depends only on a,b,c mod 24, so S(N)
is a cubic quasi-polynomial in N of period 24.  Splitting k by its residue
mod 24 makes F_k follow a fixed linear recurrence; monomials in consecutive
Fibonacci numbers are advanced by an 11x11 matrix power modulo 24^3*10^9.
"""
from math import gcd

MOD = 10 ** 9
PERIOD = 24

def _m_table():
    table = {}
    for a in range(PERIOD):
        for b in range(PERIOD):
            for c in range(PERIOD):
                vals = [1 + a + b + c,
                        16 + 8 * a + 4 * b + 2 * c,
                        81 + 27 * a + 9 * b + 3 * c,
                        256 + 64 * a + 16 * b + 4 * c]
                g = PERIOD
                for v in vals:
                    g = gcd(g, v)
                table[(a, b, c)] = g
    return table

_TABLE = _m_table()

def S(N):
    """Exact S(N) for moderate N, from residue counts modulo 24."""
    q, r = divmod(N, PERIOD)
    # Residues of numbers 1..N: residue x (0..23) occurs q times, plus one
    # extra time for x = 1..r.
    counts = [q + (1 if 1 <= x <= r else 0) for x in range(PERIOD)]
    total = 0
    for (a, b, c), m in _TABLE.items():
        total += m * counts[a] * counts[b] * counts[c]
    return total

def _poly_coeffs(r):
    """Coefficients (in q) of S(24q+r), as a cubic with integer coeffs."""
    # counts[x] = q + delta_x; expand the product over the table.
    coeff = [0, 0, 0, 0]  # constant .. q^3
    for (a, b, c), m in _TABLE.items():
        deltas = [1 if 1 <= x <= r else 0 for x in (a, b, c)]
        # (q+d1)(q+d2)(q+d3)
        e1 = sum(deltas)
        e2 = deltas[0] * deltas[1] + deltas[0] * deltas[2] + deltas[1] * deltas[2]
        e3 = deltas[0] * deltas[1] * deltas[2]
        coeff[0] += m * e3
        coeff[1] += m * e2
        coeff[2] += m * e1
        coeff[3] += m
    return coeff

def _mat_mul(A, B, mod):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(n):
                    Ci[j] = (Ci[j] + aik * Bk[j]) % mod
    return C

def _mat_vec(A, v, mod):
    return [sum(A[i][j] * v[j] for j in range(len(v))) % mod
            for i in range(len(A))]

def _mat_pow_vec(A, v, e, mod):
    # Binary exponentiation applied to a vector.
    while e:
        if e & 1:
            v = _mat_vec(A, v, mod)
        e >>= 1
        if e:
            A = _mat_mul(A, A, mod)
    return v

def solve(k_max=1234567890123):
    # Work modulo 24^3 * 10^9, then divide by 24^3 at the end.
    big_mod = PERIOD ** 3 * MOD
    # For each residue r of F_k modulo 24, 24^3 S(F_k) is a cubic polynomial
    # in F_k: substitute q = (F-r)/24 into _poly_coeffs(r).
    polys = {}
    for r in range(PERIOD):
        c0, c1, c2, c3 = _poly_coeffs(r)
        # 24^3 * (c3 q^3 + c2 q^2 + c1 q + c0), q=(F-r)/24.
        # Expand with integer arithmetic.
        # = c3 (F-r)^3 + 24 c2 (F-r)^2 + 24^2 c1 (F-r) + 24^3 c0
        A3 = c3
        A2 = -3 * r * c3 + 24 * c2
        A1 = 3 * r * r * c3 - 48 * r * c2 + 576 * c1
        A0 = -r ** 3 * c3 + 24 * r * r * c2 - 576 * r * c1 + 13824 * c0
        polys[r] = (A0, A1, A2, A3)
    # Fibonacci numbers modulo 24 have period 24.  For a fixed k0 mod 24,
    # the pair (F_k, F_{k+1}) advances by M^24 where M=[[0,1],[1,1]].
    # State: monomials F^i G^j with i+j<=3 (10 of them), plus the running
    # sum of 24^3 S(F_k) over the subsequence.
    monomials = [(i, j) for total in range(4) for i in range(total, -1, -1)
                 for j in [total - i]]
    # monomials order: (0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)
    index = {m: i for i, m in enumerate(monomials)}
    # Transformation for one step of 24 in k: (F,G) -> (F',G') where
    # F' = F_{k+24}, G' = F_{k+25}, expressed via Fibonacci numbers:
    # F_{k+24} = F_{23} F_k + F_{24} F_{k+1}  (with F_1=F_2=1 convention
    # F_{m+n} = F_m F_{n+1} + F_{m-1} F_n; here use standard Fib with
    # Fib(0)=0,Fib(1)=1, and our F_k = Fib(k).)
    fib = [0, 1]
    for _ in range(30):
        fib.append(fib[-1] + fib[-2])
    # F_{k+24} = Fib(24) F_{k+1} + Fib(23) F_k
    # F_{k+25} = Fib(25) F_{k+1} + Fib(24) F_k
    a11, a12 = fib[23], fib[24]   # F' = a11 F + a12 G
    a21, a22 = fib[24], fib[25]   # G' = a21 F + a22 G
    # Build transition matrix on monomials.
    size = len(monomials) + 1
    trans = [[0] * size for _ in range(size)]
    from math import comb
    for (i, j), row in index.items():
        # New monomial (F')^i (G')^j expanded in old monomials F^u G^v;
        # the coefficient goes to trans[row][index[(u,v)]].
        for s in range(i + 1):
            for t in range(j + 1):
                u = s + t
                v = (i - s) + (j - t)
                coeff = (comb(i, s) * a11 ** s * a12 ** (i - s) *
                         comb(j, t) * a21 ** t * a22 ** (j - t))
                trans[row][index[(u, v)]] = (trans[row][index[(u, v)]] + coeff) % big_mod
    total = 0
    # k runs 2..k_max.  Group by k0 = k mod 24, taking the first k >= 2
    # in each class as the start of the subsequence.
    for k0 in range(PERIOD):
        first = k0 if k0 >= 2 else k0 + PERIOD
        if first > k_max:
            continue
        count = (k_max - first) // PERIOD + 1
        F = fib[first] if first < len(fib) else None
        # fib list only goes to 31; first <= 25 here, fine.
        G = fib[first + 1]
        r = F % PERIOD
        A0, A1, A2, A3 = polys[r]
        # The sum accumulator row: after each step it gains
        # A0 + A1 F + A2 F^2 + A3 F^3 for the *current* F before advancing.
        # We instead apply the transition count times to a state whose
        # accumulator starts at 0, with the accumulator update using the
        # pre-step monomials: new_acc = acc + poly(F).
        mat = [row[:] for row in trans]
        acc_row = size - 1
        mat[acc_row][acc_row] = 1
        mat[acc_row][index[(0, 0)]] = (mat[acc_row][index[(0, 0)]] + A0) % big_mod
        mat[acc_row][index[(1, 0)]] = (mat[acc_row][index[(1, 0)]] + A1) % big_mod
        mat[acc_row][index[(2, 0)]] = (mat[acc_row][index[(2, 0)]] + A2) % big_mod
        mat[acc_row][index[(3, 0)]] = (mat[acc_row][index[(3, 0)]] + A3) % big_mod
        state = [0] * size
        for (i, j), idx in index.items():
            state[idx] = pow(F, i, big_mod) * pow(G, j, big_mod) % big_mod
        state = _mat_pow_vec(mat, state, count, big_mod)
        total = (total + state[acc_row]) % big_mod
    assert total % (PERIOD ** 3) == 0
    return (total // (PERIOD ** 3)) % MOD

if __name__ == "__main__":
    print(f"{solve():09d}")

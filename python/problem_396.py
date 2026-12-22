"""Problem 396: Last nine digits of the sum of weak Goodstein lengths G(n) for n < 16.
https://projecteuler.net/problem=396
Approach: Track the current base b instead of the value.  Eliminating a
digit d in position p advances b by an operator Next_p applied d times,
where Next_0(b)=b+1 and Next_{p+1}(b) is Next_p applied b+1 times; this
follows by eliminating the lower digits first.  For n<8 this is exact
small arithmetic.  For 8<=n<16 the final stage is Next_3, i.e. iterating
c -> c*2^c (with c=b+1) c times; this is evaluated modulo 10^9 keeping
residues modulo the totient chain of 10^9 to reduce exponents.
"""
MOD = 10 ** 9


def _next_exact(p, b):
    """Next_p(b) for small values, by the defining recursion."""
    if p == 0:
        return b + 1
    for _ in range(b + 1):
        b = _next_exact(p - 1, b)
    return b


def _g_exact(n):
    b = 2
    p = 0
    while n:
        if n & 1:
            b = _next_exact(p, b)
        n >>= 1
        p += 1
    return b - 2


def _phi(m):
    result = m
    x = m
    d = 2
    while d * d <= x:
        if x % d == 0:
            while x % d == 0:
                x //= d
            result -= result // d
        d += 1 if d == 2 else 2
    if x > 1:
        result -= result // x
    return result


def _iterate_c(c0, times):
    """Return c modulo MOD after applying c -> c * 2^c `times` times.

    Residues of c modulo MOD and its iterated totients are maintained;
    the exponent in 2^c modulo m is reduced using c modulo phi(m), with
    phi(m) added once c is large (valid by CRT: for the odd part Euler's
    theorem applies, and for the 2-part both exponents exceed the
    exponent of 2 in m).  While c is still small its exact value is kept.
    """
    chain = [MOD]
    while chain[-1] > 1:
        chain.append(_phi(chain[-1]))
    residues = [c0 % m for m in chain]
    exact = c0  # exact c while it stays below 10^12, else None
    for _ in range(times):
        new_residues = []
        for i, m in enumerate(chain):
            if m == 1:
                new_residues.append(0)
                continue
            if exact is not None and exact < chain[i + 1]:
                exponent = exact
            else:
                exponent = residues[i + 1] + chain[i + 1]
            new_residues.append(residues[i] * pow(2, exponent, m) % m)
        residues = new_residues
        if exact is not None:
            exact = exact * (1 << exact) if exact < 40 else None
            if exact is not None and exact >= 10 ** 12:
                exact = None
    return residues[0]


def _g_mod(n):
    """G(n) modulo MOD for 8 <= n < 16."""
    # Lower three bits first, exactly.
    b = 2
    for p in range(3):
        if (n >> p) & 1:
            b = _next_exact(p, b)
    # Final stage Next_3(b): apply Next_2 (b+1) times.  With c=b+1,
    # Next_2 sends c to c*2^c, and G = final_b - 2 = final_c - 3.
    c_final = _iterate_c(b + 1, b + 1)
    return (c_final - 3) % MOD


def solve():
    total = sum(_g_exact(n) for n in range(1, 8))
    total += sum(_g_mod(n) for n in range(8, 16))
    return str(total % MOD).zfill(9)


if __name__ == "__main__":
    print(solve())

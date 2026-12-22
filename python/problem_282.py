"""Problem 282: Sum the diagonal Ackermann values A(n, n) for n up to 6, modulo 14^8.
Approach: A(4,4)+3 is a power tower of 2s of height seven, and A(5,5), A(6,6) are towers of enormous height whose residues stabilise; towers are evaluated modulo m by totient recursion with a capped height check.
Answer: 1098988351
"""

def _phi(m):
    result, x, p = m, m, 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            result -= result // p
        p += 1 if p == 2 else 2
    if x > 1:
        result -= result // x
    return result

def _capped_tower(h, cap):
    # min(2^^h, cap)
    if h == 1 or cap <= 2:
        return min(2, cap)
    need = (cap - 1).bit_length()
    e = _capped_tower(h - 1, need)
    return cap if e >= need else min(1 << e, cap)

def _tower_mod(h, m):
    if m == 1:
        return 0
    if h == 1:
        return 2 % m
    phi = _phi(m)
    exp = _tower_mod(h - 1, phi)
    if _capped_tower(h - 1, phi) >= phi:
        exp += phi
    return pow(2, exp, m)

def solve():
    mod = 14 ** 8
    small = 1 + 3 + 7 + 61          # A(0,0) .. A(3,3)
    a44 = (_tower_mod(7, mod) - 3) % mod
    big = (_tower_mod(50, mod) - 3) % mod  # stabilised height: A(5,5), A(6,6)
    return (small + a44 + 2 * big) % mod

if __name__ == "__main__":
    print(solve())

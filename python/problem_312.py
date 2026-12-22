"""Problem 312: C(C(C(10000))) modulo 13^8, where C(n) counts Hamiltonian cycles in the Sierpinski graph S_n. https://projecteuler.net/problem=312
Approach: With P(n) and Q(n) counting Hamiltonian paths between two corners of S_n (with the third corner internal, resp. isolated), decomposing S_{n+1} into three copies of S_n gives C(n+1)=P(n)^3, P(n+1)=2 P(n)^2 Q(n), Q(n+1)=2 P(n) Q(n)^2.  From P(2)=2, Q(2)=3 this yields a closed form C(n) = 2^(3^(n-2)) * 3^((3^(n-2)-3)/2) for n >= 3, which is evaluated modulo 13^8 by nested Euler exponent reduction.
Answer: 324681947
"""
MOD = 13 ** 8

def _phi(n):
    result = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            result -= result // p
        p += 1 if p == 2 else 2
    if x > 1:
        result -= result // x
    return result

def _c_value_mod(level, mod):
    """C applied `level` times to 10000, modulo mod.

    Level 0 is 10000 itself; level k >= 1 is C of the level k-1 value.
    """
    if mod == 1:
        return 0
    if level == 0:
        return 10000 % mod
    phi_mod = _phi(mod)
    # E = 3^(x-2) where x is the previous level value; we need E modulo
    # 2*phi(mod) to get both exponents in the closed form modulo phi(mod).
    mod2 = 2 * phi_mod
    if level == 1:
        e_mod = pow(3, 10000 - 2, mod2)
    else:
        # x is enormous, so the exponent may be reduced modulo phi(mod2)
        # with phi(mod2) added back.
        phi_mod2 = _phi(mod2)
        exponent = (_c_value_mod(level - 1, phi_mod2) - 2) % phi_mod2 + phi_mod2
        e_mod = pow(3, exponent, mod2)
    exp2 = e_mod % phi_mod + phi_mod
    exp3 = (e_mod - 3) // 2 + phi_mod
    return pow(2, exp2, mod) * pow(3, exp3, mod) % mod

def solve():
    return _c_value_mod(3, MOD)

if __name__ == "__main__":
    print(solve())

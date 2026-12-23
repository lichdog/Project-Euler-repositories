"""Sum of the largest power-of-two exponents occurring in binomial rows.

https://projecteuler.net/problem=704

By Kummer's theorem, the exponent of 2 in C(n, m) is the number of
carries when m and n-m are added in binary.  Writing c_i for the carry
into bit i, the exponent is the number of i >= 1 with c_i = 1.  The
carry can switch from 0 to 1 only at a zero bit of n, and once on it
can stay on through every later bit, switching off after the top bit.
Hence the maximum is floor(log2(n)) - z, where z is the position of
the least significant zero bit of n (or 0 if there is no zero bit below
the top bit, i.e. n is one less than a power of two).  Summing over n
groups numbers by their top bit position L and least zero position z:
those n are exactly the numbers in [2^L, 2^(L+1)) congruent to
2^z - 1 modulo 2^(z+1).

Answer: 501985601490518144
"""

def count_upto(N, modulus, residue):
    """Count of integers in [0, N] congruent to residue mod modulus."""
    if N < residue:
        return 0
    return (N - residue) // modulus + 1


def S(N):
    total = 0
    L = 0
    while (1 << L) <= N:
        low = 1 << L
        high = min(N, (1 << (L + 1)) - 1)
        for z in range(L):
            modulus = 1 << (z + 1)
            residue = (1 << z) - 1
            count = count_upto(high, modulus, residue) - count_upto(
                low - 1, modulus, residue
            )
            total += (L - z) * count
        L += 1
    return total


def solve():
    assert S(100) == 389
    assert S(10**7) == 203222840
    return S(10**16)


if __name__ == "__main__":
    print(solve())

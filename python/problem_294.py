"""Problem 294: Count numbers below 10^(11^12) with digit sum 23 and divisible by 23, modulo 10^9.
Approach: Segment tables indexed by digit sum and residue are combined by convolution, packed into big integers via Kronecker substitution, and raised to the required number of digit positions by binary exponentiation.
Answer: 789184709
"""

_MOD = 10 ** 9

def _combine(a, b, len_a):
    shift = pow(10, len_a, 23)
    bp = [[0] * 23 for _ in range(24)]
    for s in range(24):
        for m in range(23):
            bp[s][(shift * m) % 23] = b[s][m]
    def encode(mat):
        x = 0
        for s in range(24):
            for m in range(23):
                if mat[s][m]:
                    x += mat[s][m] << (72 * (s * 64 + m))
        return x
    prod = encode(a) * encode(bp)
    data = prod.to_bytes((prod.bit_length() + 7) // 8, "little")
    c = [[0] * 23 for _ in range(24)]
    for s in range(24):
        for m in range(45):
            pos = (s * 64 + m) * 9
            chunk = data[pos:pos + 9]
            if chunk:
                val = int.from_bytes(chunk, "little")
                if val:
                    c[s][m % 23] = (c[s][m % 23] + val) % _MOD
    return c

def solve():
    k = 11 ** 12
    res = [[0] * 23 for _ in range(24)]
    res[0][0] = 1
    len_res = 0
    base = [[0] * 23 for _ in range(24)]
    for d in range(10):
        base[d][d % 23] = 1
    len_base = 1
    while k:
        if k & 1:
            res = _combine(res, base, len_res)
            len_res += len_base
        k >>= 1
        if k:
            base = _combine(base, base, len_base)
            len_base *= 2
    return res[23][0]

if __name__ == "__main__":
    print(solve())

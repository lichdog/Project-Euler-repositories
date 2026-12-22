"""Problem 154: Count coefficients of (x+y+z)^200000 that are multiples of 10^12.
Approach: Convert divisibility to base-2 and base-5 digit-sum thresholds; count the base-5 condition with bitsets over unordered triples, then subtract base-2 failures by inclusion-exclusion.
Answer: 479742450
"""
def solve():
    n = 200000
    s2 = [bin(i).count("1") for i in range(n + 1)]
    s5 = [0] * (n + 1)
    for i in range(1, n + 1):
        s5[i] = s5[i // 5] + i % 5
    size = (n + 8) // 8
    bytes_b5 = [bytearray(size) for _ in range(30)]
    bytes_b2 = [bytearray(size) for _ in range(18)]
    bytes_r5 = [bytearray(size) for _ in range(30)]
    bytes_r2 = [bytearray(size) for _ in range(18)]
    for i in range(n + 1):
        bytes_b5[s5[i]][i >> 3] |= 1 << (i & 7)
        bytes_b2[s2[i]][i >> 3] |= 1 << (i & 7)
        j = n - i
        bytes_r5[s5[i]][j >> 3] |= 1 << (j & 7)
        bytes_r2[s2[i]][j >> 3] |= 1 << (j & 7)
    b5 = [int.from_bytes(x, "little") for x in bytes_b5]
    b2 = [int.from_bytes(x, "little") for x in bytes_b2]
    r5_eq = [int.from_bytes(x, "little") for x in bytes_r5]
    r2_eq = [int.from_bytes(x, "little") for x in bytes_r2]
    r5 = [0] * 31
    for i in range(29, -1, -1):
        r5[i] = r5[i + 1] | r5_eq[i]
    r2_low = []
    acc = 0
    for i in range(18):
        acc |= r2_eq[i]
        r2_low.append(acc)
    mask_b = (1 << (n // 2 + 1)) - 1
    mask_r = (1 << (n // 2 + n // 3 + 1)) - 1
    b5_small = [x & mask_b for x in b5]
    r5_small = [x & mask_r for x in r5]
    unordered = 0
    for a in range(n // 3 + 1):
        need = 56 - s5[a]
        bits = 0
        for j in range(max(0, need - 29), 30):
            bits |= b5_small[j] & (r5_small[need - j] >> a)
        hi = (n - a) // 2
        unordered += ((bits >> a) & ((1 << (hi - a + 1)) - 1)).bit_count()
    equal_ab = sum(1 for a in range(n // 3 + 1) if 2 * s5[a] + s5[n - 2 * a] >= 56)
    equal_bc = sum(1 for b in range((n + 2) // 3, n // 2 + 1) if s5[n - 2 * b] + 2 * s5[b] >= 56)
    equal_abc = 1 if n % 3 == 0 and 3 * s5[n // 3] >= 56 else 0
    ordered = 6 * unordered - 3 * equal_ab - 3 * equal_bc + equal_abc
    low_b2 = sum(b2[:6])
    low_r2 = r2_low[5]
    f1 = f2 = f3 = 0
    for a in range(n + 1):
        if s2[a] > 5:
            continue
        need5 = 56 - s5[a]
        bits5 = 0
        for j in range(max(0, need5 - 29), 30):
            bits5 |= b5[j] & (r5[need5 - j] >> a)
        need2 = 17 - s2[a]
        bits2 = 0
        for i in range(need2 + 1):
            t = need2 - i
            if t >= 17:
                bits2 |= b2[i] & ((1 << (n - a + 1)) - 1)
            else:
                bits2 |= b2[i] & (r2_low[t] >> a)
        bits = bits5 & bits2
        f1 += bits.bit_count()
        bits_b = bits & low_b2
        f2 += bits_b.bit_count()
        f3 += (bits_b & (low_r2 >> a)).bit_count()
    return ordered - (3 * f1 - 3 * f2 + f3)
if __name__ == "__main__":
    print(solve())

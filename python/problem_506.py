"""Problem 506: Sum of the first 10^14 clock-sequence values, modulo 123454321.
https://projecteuler.net/problem=506
Approach: The starting position in the repeating digit pattern 123432 repeats every 15 values, and each such value gains exactly the next six pattern digits, giving an affine recurrence v -> 10^6 v + A for each residue class modulo 15; sum each geometric-affine progression by binary splitting.
"""
MOD = 123454321
PATTERN = [1, 2, 3, 4, 3, 2]


def first_values(count=15):
    """Return (value, next pattern position) for v_1 .. v_count."""
    pos = 0
    out = []
    for n in range(1, count + 1):
        total = 0
        value = 0
        while total < n:
            d = PATTERN[pos % 6]
            value = value * 10 + d
            total += d
            pos += 1
        out.append((value, pos % 6))
    return out


def rotation_number(start):
    value = 0
    for i in range(6):
        value = value * 10 + PATTERN[(start + i) % 6]
    return value


def affine_sum(v0, a, terms):
    """Sum of v0, B v0 + a, B^2 v0 + a(B+1), ... modulo MOD, B = 10^6."""
    base = 10 ** 6 % MOD
    # Binary splitting of a segment: (B^len, G, H) where
    # G = 1 + B + ... + B^(len-1), H = sum_{t<len} (1 + ... + B^(t-1)).
    # Start with the empty segment and append blocks from the binary
    # expansion of terms, largest first.
    length = 0
    power = 1
    g = 0
    h = 0
    for bit in bin(terms)[2:]:
        # Double the current segment.
        h = (h + length * g + power * h) % MOD
        g = (g + power * g) % MOD
        power = power * power % MOD
        length *= 2
        if bit == "1":
            # Append one term: new G gains B^length, new H gains G_old.
            h = (h + g) % MOD
            g = (g + power) % MOD
            power = power * base % MOD
            length += 1
    return (v0 * g + a * h) % MOD


def S(n):
    total = 0
    for r, (value, pos) in enumerate(first_values(), start=1):
        if r > n:
            break
        terms = (n - r) // 15 + 1
        total = (total + affine_sum(value % MOD, rotation_number(pos), terms)) % MOD
    return total


def solve(n=10**14):
    return S(n)


if __name__ == "__main__":
    print(solve())

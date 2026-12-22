"""Problem 467: The smallest common superinteger of the prime and composite digital-root strings of length 10000, modulo 10^9+7.
https://projecteuler.net/problem=467
Approach: The required string is the lexicographically smallest shortest common supersequence of the two digital-root strings.  It is built greedily: at each step try the smaller available next digit first and keep it exactly when the shortest-common-supersequence length drops by one.  Suffix longest-common-subsequence lengths needed for those tests come from the bit-parallel LCS algorithm run on the reversed strings, storing one bitset per prefix.
Answer: {ans}
"""

def _digital_roots(n):
    limit = 200000
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
    primes = []
    composites = []
    for value in range(2, limit + 1):
        if sieve[value]:
            if len(primes) < n:
                primes.append(1 + (value - 1) % 9)
        elif value >= 4 and len(composites) < n:
            composites.append(1 + (value - 1) % 9)
        if len(primes) == n and len(composites) == n:
            break
    assert len(primes) == n and len(composites) == n
    return primes, composites

def _superinteger(a, b):
    n = len(a)
    rev_a = a[::-1]
    rev_b = b[::-1]
    masks = {}
    for pos, digit in enumerate(rev_b):
        masks[digit] = masks.get(digit, 0) | (1 << pos)
    # bitsets[i] is the bit-parallel LCS state for rev_a[:i] against rev_b.
    bitsets = [0] * (n + 1)
    state = 0
    for i, digit in enumerate(rev_a, 1):
        u = state | masks.get(digit, 0)
        state = u & ~(u - ((state << 1) | 1))
        bitsets[i] = state
    full_masks = [(1 << k) - 1 for k in range(n + 1)]

    def suffix_lcs(i, j):
        # LCS(a[i:], b[j:]) = LCS of the corresponding reversed prefixes.
        return (bitsets[n - i] & full_masks[n - j]).bit_count()

    def scs(i, j):
        return (n - i) + (n - j) - suffix_lcs(i, j)

    result = []
    i = j = 0
    while i < n and j < n:
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
            continue
        current = scs(i, j)
        for digit in sorted({a[i], b[j]}):
            ni = i + (digit == a[i])
            nj = j + (digit == b[j])
            if 1 + scs(ni, nj) == current:
                result.append(digit)
                i, j = ni, nj
                break
    result.extend(a[i:])
    result.extend(b[j:])
    return result

def solve(n=10000):
    a, b = _digital_roots(n)
    digits = _superinteger(a, b)
    value = 0
    for digit in digits:
        value = (value * 10 + digit) % 1000000007
    return value

if __name__ == "__main__":
    print(solve())

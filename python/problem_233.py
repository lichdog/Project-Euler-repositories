"""Problem 233: Sum all N up to 10^11 whose circle through the corners of an N by N square contains exactly 420 lattice points.
Approach: Substituting X=2x-N, Y=2y-N gives X^2+Y^2=2N^2, so the lattice point count is 4 times the product of (2e+1) over primes p=1 mod 4 dividing N with exponent e. Needing that product to be 105 fixes the exponent patterns of those primes; enumerate the resulting cores and multiply each by the prefix sum of multipliers whose prime factors are all 2 or 3 mod 4.
Answer: 271204031455541309
"""
def solve(limit=10 ** 11):
    # Smallest possible core is 5^3*13^2*17, bounding the multiplier.
    max_multiplier = limit // 359125
    spf = list(range(max_multiplier + 1))
    for i in range(2, int(max_multiplier ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, max_multiplier + 1, i):
                if spf[j] == j:
                    spf[j] = i
    # prefix[m] = sum of integers up to m with no prime factor 1 mod 4.
    prefix = [0] * (max_multiplier + 1)
    for m in range(1, max_multiplier + 1):
        x = m
        ok = True
        while x > 1:
            p = spf[x]
            if p % 4 == 1:
                ok = False
                break
            while x % p == 0:
                x //= p
        prefix[m] = prefix[m - 1] + (m if ok else 0)

    # Primes 1 mod 4; the largest needed is the exponent-1 prime in the
    # (1,2,3) pattern with the smallest other two primes.
    prime_limit = limit // (5 ** 3 * 13 ** 2)
    sieve = bytearray(b"\x01") * (prime_limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(prime_limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(prime_limit + 1) if sieve[i] and i % 4 == 1]

    total = 0

    def add_core(core):
        nonlocal total
        total += core * prefix[min(limit // core, max_multiplier)]

    # Exponent pattern (1, 2, 3) on three distinct primes.
    for p in primes:
        if p ** 3 > limit:
            break
        for q in primes:
            if q == p:
                continue
            core0 = p ** 3 * q * q
            if core0 > limit:
                if q > p:
                    break
                continue
            r_max = limit // core0
            for r in primes:
                if r > r_max:
                    break
                if r != p and r != q:
                    add_core(core0 * r)
    # Two-prime patterns; ordered pairs cover both exponent assignments.
    # The one-prime pattern (52) is impossible since 5^52 > limit.
    for e1, e2 in [(3, 7), (2, 10), (1, 17)]:
        for p in primes:
            if p ** e1 > limit:
                break
            q_max = int(round((limit // p ** e1) ** (1 / e2))) + 2
            for q in primes:
                if q > q_max:
                    break
                if q != p and p ** e1 * q ** e2 <= limit:
                    add_core(p ** e1 * q ** e2)
    return total

if __name__ == "__main__":
    print(solve())

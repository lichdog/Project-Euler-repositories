"""Problem 536: Sum of m <= 10^12 with a^(m+3) = a (mod m) for all a.
https://projecteuler.net/problem=536
Approach: Such m are exactly the squarefree m with p-1 dividing m+2 for every prime p dividing m.  Depth-first search over increasing prime factors, maintaining L = lcm of the p-1 (which must divide the final m+2 and be coprime to m apart from a factor 2); when L is large the remaining factor is forced into a single residue class modulo L/2 and is checked directly instead of branching.
"""
from math import gcd, isqrt


def _primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]], sieve


PRIMES, _IS_PRIME = _primes_upto(1_000_000)


def is_prime(n):
    if n < 2:
        return False
    if n < len(_IS_PRIME):
        return bool(_IS_PRIME[n])
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factorize(n):
    factors = {}
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors[p] = e
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def S(limit):
    primes, _ = _primes_upto(isqrt(limit) + 1)
    answer = 1  # m = 1
    # Stack entries: (m, L, index of largest prime factor, number of factors).
    stack = [(2, 1, 0, 1)]
    while stack:
        m, L, last, depth = stack.pop()
        if (m + 2) % L == 0:
            answer += m
        last_prime = primes[last]
        if depth == 1:
            max_p = isqrt(limit // 2)
            for i in range(1, len(primes)):
                p = primes[i]
                if p > max_p:
                    break
                stack.append((2 * p, p - 1, i, 2))
            continue
        if depth == 2:
            max_q = isqrt(limit // m)
            for i in range(last + 1, len(primes)):
                q = primes[i]
                if q > max_q:
                    break
                m1 = m * q
                L1 = L // gcd(L, q - 1) * (q - 1)
                if gcd(m1, L1) == 2:
                    stack.append((m1, L1, i, 3))
            # A final prime factor q > max_q must satisfy q-1 | m+2 = 2(p+1)
            # with q > p, leaving only q = p+2 or q = 2p+3.
            p = last_prime
            for q in (p + 2, 2 * p + 3):
                if q > max_q and m * q <= limit and is_prime(q) and (m * q + 2) % L == 0:
                    answer += m * q
            continue
        # Depth >= 3.  The remaining factor t must satisfy
        # m*t = -2 (mod L), i.e. t = -(m/2)^{-1} (mod L/2).
        t_max = limit // m
        modulus = L // 2
        if t_max <= modulus:
            # At most one possible remaining factor; check it directly.
            t0 = (-pow(m // 2, -1, modulus)) % modulus if modulus > 1 else 0
            t = t0 if t0 > 1 else modulus
            if t <= t_max and t > last_prime:
                if t <= last_prime * last_prime:
                    # Composite t would have a prime factor <= last_prime.
                    if (m + 2) % (t - 1) == 0 and is_prime(t):
                        answer += m * t
                else:
                    factors = factorize(t)
                    if all(
                        e == 1 and p > last_prime for p, e in factors.items()
                    ) and all((m * t + 2) % (p - 1) == 0 for p in factors):
                        answer += m * t
            continue
        # Branch on the next prime factor (at least two more factors), and
        # separately handle a single final prime factor above the branch range.
        max_r = isqrt(limit // m)
        for i in range(last + 1, len(primes)):
            r = primes[i]
            if r > max_r:
                break
            m1 = m * r
            L1 = L // gcd(L, r - 1) * (r - 1)
            if gcd(m1, L1) == 2:
                stack.append((m1, L1, i, depth + 1))
        if t_max // modulus <= 64:
            # Enumerate the residue class for a final prime factor.
            t = (-pow(m // 2, -1, modulus)) % modulus if modulus > 1 else 0
            if t <= max_r:
                t += ((max_r - t) // modulus + 1) * modulus
            while t <= t_max:
                if t > last_prime and (m + 2) % (t - 1) == 0 and is_prime(t):
                    answer += m * t
                t += modulus
        else:
            # A final prime q satisfies q-1 | m+2; enumerate divisors.
            divisors = [1]
            for p, e in factorize(m + 2).items():
                divisors = [d * p**i for d in divisors for i in range(e + 1)]
            for d in divisors:
                q = d + 1
                if (
                    q > max_r
                    and q <= t_max
                    and is_prime(q)
                    and (m * q + 2) % L == 0
                ):
                    answer += m * q
    return answer


def solve():
    return S(10**12)


if __name__ == "__main__":
    print(solve())

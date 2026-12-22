"""Problem 241: Sum all n up to 10^18 for which sigma(n)/n is an odd multiple of one half.
Approach: Write 2*sigma(n)=m*n with m odd; abundancy bounds give m<=13. Depth-first search over distinct prime factors in increasing order, tracking n and sigma(n). The remaining multiplier F=m*n/(2*sigma(n)), in lowest terms u/v, forces v to divide the remaining part of n, which caps the next prime at the smallest prime factor of v; a one-prime-power remainder is forced to a single candidate prime, and a maximal-multiplier estimate prunes the rest.
Answer: 482316491800641154
"""
import bisect
import math

LIMIT = 10 ** 18

def _primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit + 1) if sieve[i]]

def _is_prime(n):
    if n < 2:
        return False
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

def solve():
    primes = _primes_upto(2_000_000)
    log_product = [0.0]
    log_multiplier = [0.0]
    for p in primes:
        log_product.append(log_product[-1] + math.log(p))
        log_multiplier.append(log_multiplier[-1] + math.log(p / (p - 1)))
    solutions = []

    def search(m, start, n, sigma):
        numerator, denominator = m * n, 2 * sigma
        common = math.gcd(numerator, denominator)
        u, v = numerator // common, denominator // common
        if u == v:
            solutions.append(n)
            return
        if u < v:
            return
        budget = LIMIT // n
        if v > budget:
            return
        # Even using the smallest available primes, the remaining
        # multiplier cannot exceed the product of p/(p-1) over as many
        # of them as fit in the budget.
        count = bisect.bisect_right(
            log_product, log_product[start] + math.log(budget)) - start
        if log_multiplier[start + count] - log_multiplier[start] \
                < math.log(u / v) - 1e-12:
            return
        last = primes[start - 1] if start else 1
        # Remainder a single prime power q^e: q is forced near 1/(F-1).
        q = (v + (u - v) - 1) // (u - v)
        if q > last and _is_prime(q):
            power, exponent = q, 1
            while power <= budget:
                sigma_power = (q ** (exponent + 1) - 1) // (q - 1)
                if 2 * sigma * sigma_power == m * n * power:
                    solutions.append(n * power)
                if power > budget // q:
                    break
                power *= q
                exponent += 1
        # Otherwise at least two distinct primes remain. The next prime
        # q satisfies q > 1/(F-1), q^2 < budget and
        # (q-1)*ln(q) <= ln(budget)/ln(F).
        q_min = max(last + 1, v // (u - v) + 1)
        q_max = math.isqrt(budget - 1) if budget > 1 else 0
        if budget > 1:
            bound = math.log(budget) / math.log(u / v)
            lo, hi = 2, max(3, q_max)
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if (mid - 1) * math.log(mid) <= bound:
                    lo = mid
                else:
                    hi = mid - 1
            q_max = min(q_max, lo + 1)
        if q_max < q_min:
            return
        if v > 1:
            smallest_factor = None
            for p in primes:
                if p > q_max or p * p > v:
                    break
                if v % p == 0:
                    smallest_factor = p
                    break
            if smallest_factor is None and q_max * q_max >= v:
                smallest_factor = v
            if smallest_factor is not None:
                q_max = min(q_max, smallest_factor)
                if q_max < q_min:
                    return
        index = bisect.bisect_left(primes, q_min, start)
        while index < len(primes) and primes[index] <= q_max:
            q = primes[index]
            power, exponent = q, 1
            while power <= budget:
                sigma_power = (q ** (exponent + 1) - 1) // (q - 1)
                search(m, index + 1, n * power, sigma * sigma_power)
                if power > budget // q:
                    break
                power *= q
                exponent += 1
            index += 1

    for m in range(1, 14, 2):
        search(m, 0, 1, 1)
    return sum(solutions)

if __name__ == "__main__":
    print(solve())

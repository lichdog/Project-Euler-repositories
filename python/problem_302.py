"""Problem 302: Count strong Achilles numbers below 10^18. https://projecteuler.net/problem=302
Approach: In a strong Achilles number the largest prime factor has exponent at least 3 (otherwise it would occur only to the first power in the totient), so all other prime factors are at most 4000.  Enumerate those small prime factors by DFS; for the largest prime, the prime factors occurring to the first power in q-1 must be covered by the small part, which restricts q to a short candidate list indexed by that set of primes, and uncovered requirements force q = 1 modulo a small integer.  Finally check that both exponent gcds are 1.
Answer: 1170060
"""
from bisect import bisect_right
from math import gcd

LIMIT = 10 ** 18

def solve(limit=LIMIT):
    maxp = int(round(limit ** (1 / 3))) + 2
    sieve = bytearray(b"\x01") * (maxp + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(maxp ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
    primes = [i for i in range(2, maxp + 1) if sieve[i]]
    spf = list(range(maxp + 1))
    for p in primes:
        if p * p > maxp:
            break
        for j in range(p * p, maxp + 1, p):
            if spf[j] == j:
                spf[j] = p

    def factorise(x):
        out = {}
        while x > 1:
            r = spf[x]
            c = 0
            while x % r == 0:
                x //= r
                c += 1
            out[r] = c
        return out

    small_primes = [p for p in primes if p <= 4000]
    pidx = {p: i for i, p in enumerate(small_primes)}

    # Candidate largest primes q, grouped by the set of primes occurring
    # to the first power in q-1 (as a bitmask over small primes).
    cand_by_mask = {}
    for q in primes:
        if q <= 2:
            continue
        bad = [r for r, c in factorise(q - 1).items() if c == 1]
        if bad and max(bad) > 4000:
            continue
        mask = 0
        for r in bad:
            mask |= 1 << pidx[r]
        cand_by_mask.setdefault(mask, []).append(q)

    fac_cache = {}

    def fac_pm1(p):
        if p not in fac_cache:
            fac_cache[p] = factorise(p - 1)
        return fac_cache[p]

    # Cache, for an allowed-prime mask, the sorted list of candidate
    # largest primes whose bad set is contained in the allowed set.
    cand_cache = {}

    def candidates(allowed_mask):
        if allowed_mask in cand_cache:
            return cand_cache[allowed_mask]
        bits = [i for i in range(len(small_primes)) if allowed_mask >> i & 1]
        submasks = [0]
        for b in bits:
            submasks += [m | (1 << b) for m in submasks]
        out = []
        for mask in submasks:
            lst = cand_by_mask.get(mask)
            if lst:
                out.extend(lst)
        out.sort()
        cand_cache[allowed_mask] = out
        return out

    count = 0

    def process_prefix(factors, product, allowed_mask, phi_prefix, g_prefix):
        nonlocal count
        prev = factors[-1][0]
        qmax = int(round((limit / product) ** (1 / 3))) + 2
        while (qmax + 1) ** 3 * product < limit:
            qmax += 1
        while qmax ** 3 * product >= limit:
            qmax -= 1
        if qmax <= prev:
            return
        prefix_set = {p for p, _ in factors}
        required = set()
        for p, e in factors:
            if e == 2 and not any(p != q and (q - 1) % p == 0 for q, _ in factors):
                required.add(p)
            for r, c in fac_pm1(p).items():
                if c == 1 and r not in prefix_set:
                    if not any(q != p and (q - 1) % r == 0 for q, _ in factors):
                        required.add(r)
        req_mod = 1
        for r in required:
            req_mod *= r
        if req_mod + 1 > qmax and req_mod > 1:
            return
        cand = candidates(allowed_mask)
        lo = bisect_right(cand, prev)
        hi = bisect_right(cand, qmax)
        for qi in range(lo, hi):
            q = cand[qi]
            if req_mod > 1 and (q - 1) % req_mod:
                continue
            val = product * q * q * q
            e = 3
            while val < limit:
                if gcd(g_prefix, e) == 1:
                    phi = dict(phi_prefix)
                    phi[q] = phi.get(q, 0) + e - 1
                    for r, c in fac_pm1(q).items():
                        phi[r] = phi.get(r, 0) + c
                    # By construction no totient exponent equals 1.
                    g = 0
                    for v in phi.values():
                        g = gcd(g, v)
                        if g == 1:
                            break
                    if g == 1:
                        count += 1
                if val > limit // q:
                    break
                val *= q
                e += 1

    def dfs(start, product, factors, allowed_mask, phi_prefix, g_prefix):
        if factors:
            process_prefix(factors, product, allowed_mask, phi_prefix, g_prefix)
        for idx in range(start, len(small_primes)):
            p = small_primes[idx]
            if product * p ** 5 >= limit:
                break
            new_allowed = allowed_mask | (1 << pidx[p])
            for r in fac_pm1(p):
                if r <= 4000:
                    new_allowed |= 1 << pidx[r]
            val = product * p * p
            e = 2
            while val * p ** 3 < limit:
                phi = dict(phi_prefix)
                phi[p] = phi.get(p, 0) + e - 1
                for r, c in fac_pm1(p).items():
                    phi[r] = phi.get(r, 0) + c
                factors.append((p, e))
                dfs(idx + 1, val, factors, new_allowed, phi, gcd(g_prefix, e))
                factors.pop()
                if val > limit // p:
                    break
                val *= p
                e += 1

    dfs(0, 1, [], 0, {}, 0)
    return count

if __name__ == "__main__":
    print(solve())

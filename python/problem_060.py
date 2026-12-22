"""Lowest sum of five primes whose pairwise concatenations are all prime.

Approach: build a compatibility graph on primes below 10000 (concatenation
in both orders prime, tested by Miller-Rabin) and search for the minimum-sum
5-clique with branch-and-bound pruning.
Answer: 26033
"""


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13):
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


def concat(a, b):
    return int(str(a) + str(b))


def solve():
    limit = 10_000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit:i] = b"\x00" * ((limit - 1 - i * i) // i + 1)
    primes = [p for p in range(3, limit) if sieve[p]]
    neighbours = {p: set() for p in primes}
    for i, p in enumerate(primes):
        for q in primes[i + 1:]:
            # Concatenation is p+q (mod 3); distinct residues mod 3 give a
            # multiple of 3, so only equal residues (or 3 itself) can work.
            if p != 3 and p % 3 != q % 3:
                continue
            if is_prime(concat(p, q)) and is_prime(concat(q, p)):
                neighbours[p].add(q)
                neighbours[q].add(p)

    best = [float("inf")]

    def search(chosen, candidates, total):
        if len(chosen) == 5:
            best[0] = min(best[0], total)
            return
        need = 5 - len(chosen)
        if len(candidates) < need:
            return
        if total + sum(candidates[:need]) >= best[0]:
            return
        for i, p in enumerate(candidates):
            rest = candidates[i + 1:]
            if len(rest) < need - 1:
                break
            if total + p + sum(rest[:need - 1]) >= best[0]:
                break
            search(chosen + [p],
                   [q for q in rest if q in neighbours[p]],
                   total + p)

    search([], primes, 0)
    return best[0]


if __name__ == "__main__":
    print(solve())

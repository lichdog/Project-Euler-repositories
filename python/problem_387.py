"""Problem 387: Sum of strong right-truncatable Harshad primes below 10^14.
https://projecteuler.net/problem=387
Approach: Breadth-first generation of right-truncatable Harshad numbers;
those whose quotient by their digit sum is prime are extended by one digit
and tested for primality with deterministic Miller-Rabin for this range.
"""


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    # Deterministic for n < 3.3e24 with these bases.
    for a in (2, 3, 5, 7, 11, 13, 17):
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


def _sum_below(limit):
    total = 0
    # (value, digit sum) for right-truncatable Harshad numbers.
    level = [(d, d) for d in range(1, 10)]
    while level:
        nxt = []
        for value, dsum in level:
            if value >= limit:
                continue
            if _is_prime(value // dsum):
                for d in range(10):
                    cand = value * 10 + d
                    if cand < limit and _is_prime(cand):
                        total += cand
            for d in range(10):
                cand = value * 10 + d
                if cand < limit and cand % (dsum + d) == 0:
                    nxt.append((cand, dsum + d))
        level = nxt
    return total


def solve():
    return _sum_below(10 ** 14)


if __name__ == "__main__":
    print(solve())

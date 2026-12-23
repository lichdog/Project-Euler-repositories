"""Problem 516: Sum of n <= 10^12 whose totient is 5-smooth, modulo 2^32.
https://projecteuler.net/problem=516
Approach: If a prime p > 5 divides n then p-1 must be 5-smooth and p occurs only to the first power, while 2, 3, 5 may occur to any power.  Enumerate the smooth part and subsets of the candidate primes, pruning a subtree once at most one further prime can fit by using prefix sums of the candidates.
"""
import bisect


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
    # Deterministic Miller-Rabin bases for n < 2^64.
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


def smooth_numbers(limit):
    out = []
    a = 1
    while a <= limit:
        b = a
        while b <= limit:
            c = b
            while c <= limit:
                out.append(c)
                if c > limit // 5:
                    break
                c *= 5
            if b > limit // 3:
                break
            b *= 3
        if a > limit // 2:
            break
        a *= 2
    return out


def S(limit):
    candidates = sorted({h + 1 for h in smooth_numbers(limit)
                         if h >= 6 and is_prime(h + 1)})
    prefix = [0]
    for p in candidates:
        prefix.append(prefix[-1] + p)
    total = 0
    for smooth in smooth_numbers(limit):
        stack = [(0, smooth)]
        while stack:
            index, value = stack.pop()
            room = limit // value
            if index >= len(candidates) or candidates[index] > room:
                total += value
                continue
            if candidates[index] ** 2 > room:
                # At most one more candidate prime can be included.
                end = bisect.bisect_right(candidates, room, index)
                total += value * (1 + prefix[end] - prefix[index])
                continue
            stack.append((index + 1, value))
            stack.append((index + 1, value * candidates[index]))
    return total


def solve(limit=10**12):
    return S(limit) % (1 << 32)


if __name__ == "__main__":
    print(solve())

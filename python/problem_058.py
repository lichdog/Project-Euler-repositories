"""Side length of the square spiral where diagonal primes first drop below
ten percent of the diagonal entries.

Approach: walk outward layer by layer, testing the four new corners with a
deterministic Miller-Rabin test, and track the running prime ratio.
Answer: 26241
"""


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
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


def solve():
    primes = 0
    total = 1
    side = 1
    while True:
        side += 2
        corner = side * side
        for k in range(4):
            if is_prime(corner - k * (side - 1)):
                primes += 1
        total += 4
        if primes * 10 < total:
            return side


if __name__ == "__main__":
    print(solve())

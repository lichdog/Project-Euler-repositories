"""Problem 671: Colouring a loop of width 2 and length n with k colours.
https://projecteuler.net/problem=671
Approach: Tilings of the loop are counted up to rotation.  For a fixed seam
the transfer state records, per row, a crossing tile's remaining length and
the colours at the cut; colours are tracked relative to the seam colours
(distinguished colours A and B, or one colour for a vertical domino at the
seam), which makes the return-to-the-same-state count exact with a small
abstract state space.  Burnside's lemma over the cyclic rotation group
combines the fixed-seam traces for each divisor of n; the required n is
prime and the length-1 trace is zero, leaving trace/n.
"""
import math
import random

import numpy as np

MOD = 1_000_004_321


def _states(distinguished):
    states = []
    for st in range(3):
        for sb in range(3):
            for tt in range(distinguished + 2):
                for tb in range(distinguished + 3):
                    others = []
                    for token in (tt, tb):
                        if token >= distinguished and token not in others:
                            others.append(token)
                    if others != list(range(distinguished, distinguished + len(others))):
                        continue
                    if tt == tb and not (st == 0 and sb == 0):
                        continue
                    states.append((st, sb, tt, tb))
    return states


def _canon(distinguished, x, y):
    mapping, out = {}, []
    for colour in (x, y):
        if colour < distinguished:
            out.append(colour)
        elif colour in mapping:
            out.append(mapping[colour])
        else:
            token = distinguished + len(mapping)
            mapping[colour] = token
            out.append(token)
    return tuple(out)


def _transition(k, distinguished):
    states = _states(distinguished)
    index = {state: i for i, state in enumerate(states)}
    matrix = np.zeros((len(states), len(states)), dtype=np.int64)
    for st, sb, ct, cb in states:
        options = []
        if st > 0 and sb > 0:
            options.append((st - 1, sb - 1, ct, cb))
        elif st > 0:
            for length in (1, 2, 3):
                for col in range(k):
                    if col != cb and col != ct:
                        options.append((st - 1, length - 1, ct, col))
        elif sb > 0:
            for length in (1, 2, 3):
                for col in range(k):
                    if col != ct and col != cb:
                        options.append((length - 1, sb - 1, col, cb))
        else:
            for col in range(k):
                if col != ct and col != cb:
                    options.append((0, 0, col, col))
            if ct == cb:
                for lt in (1, 2, 3):
                    for lb in (1, 2, 3):
                        for colt in range(k):
                            if colt == ct:
                                continue
                            for colb in range(k):
                                if colb != cb and colb != colt:
                                    options.append((lt - 1, lb - 1, colt, colb))
        for nst, nsb, nct, ncb in options:
            tt, tb = _canon(distinguished, nct, ncb)
            matrix[index[(st, sb, ct, cb)], index[(nst, nsb, tt, tb)]] += 1
    return states, matrix


def _mat_mul(a, b):
    """Matrix product modulo MOD, splitting entries into 15-bit chunks."""
    a0, a1 = a & 0x7FFF, a >> 15
    b0, b1 = b & 0x7FFF, b >> 15
    result = (
        (a0 @ b0) % MOD
        + (((a0 @ b1 + a1 @ b0) % MOD) << 15)
        + (((a1 @ b1) % MOD) << 30)
    )
    return result % MOD


def _mat_pow(matrix, power):
    result = np.eye(len(matrix), dtype=np.int64)
    while power:
        if power & 1:
            result = _mat_mul(result, matrix)
        matrix = _mat_mul(matrix, matrix)
        power >>= 1
    return result


def trace(k, n):
    """Fixed-seam labelled tilings of a loop of length n."""
    total = 0
    states, matrix = _transition(k, 2)
    index = {state: i for i, state in enumerate(states)}
    power = _mat_pow(matrix, n)
    for st in range(3):
        for sb in range(3):
            i = index[(st, sb, 0, 1)]
            total += k * (k - 1) * int(power[i, i])
    states, matrix = _transition(k, 1)
    index = {state: i for i, state in enumerate(states)}
    power = _mat_pow(matrix, n)
    i = index[(0, 0, 0, 0)]
    total += k * int(power[i, i])
    return total % MOD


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


def _factor(n, factors):
    if n == 1:
        return
    if _is_prime(n):
        factors.append(n)
        return
    while True:
        x = random.randrange(2, n)
        y, c, d = x, random.randrange(1, n), 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            break
    _factor(d, factors)
    _factor(n // d, factors)


def colourings(k, n):
    """Loop tilings up to rotation, by Burnside's lemma."""
    factors = []
    _factor(n, factors)
    divisors = {1}
    for p in factors:
        divisors |= {d * p for d in list(divisors)}
    total = 0
    for g in divisors:
        # Rotations with gcd(n, r) = g number phi(n/g); each fixes
        # trace(k, g) labelled tilings.
        m = n // g
        phi = m
        for p in set(factors):
            if m % p == 0:
                phi -= phi // p
        total += (phi % MOD) * trace(k, g)
    return total % MOD * pow(n % MOD, -1, MOD) % MOD


def solve():
    return colourings(10, 10_004_003_002_001)


if __name__ == "__main__":
    print(solve())

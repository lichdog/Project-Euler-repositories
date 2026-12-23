"""Problem 511: Last nine digits of Seq(1234567898765, 4321).
https://projecteuler.net/problem=511
Approach: With P(x) = sum_{d|n} x^d in the cyclic group ring of order k, Seq(n,k) is the coefficient of x^(-n) in P(x)^n.  Exponentiate by squaring with cyclic convolutions evaluated exactly modulo 10^9 via three NTT primes and CRT.
"""
import numpy as np

MOD_OUT = 10**9
NTT_PRIMES = [(998244353, 3), (1004535809, 3), (469762049, 3)]
_PLANS = {}


def _plan(size, mod, root, invert):
    key = (size, mod, invert)
    if key in _PLANS:
        return _PLANS[key]
    bits = size.bit_length() - 1
    indices = np.arange(size)
    rev = np.zeros(size, dtype=int)
    for i in range(bits):
        rev = (rev << 1) | ((indices >> i) & 1)
    stages = []
    length = 2
    while length <= size:
        wlen = pow(root, (mod - 1) // length, mod)
        if invert:
            wlen = pow(wlen, mod - 2, mod)
        w = np.empty(length // 2, dtype=np.int64)
        w[0] = 1
        for i in range(1, length // 2):
            w[i] = w[i - 1] * wlen % mod
        stages.append((length, w))
        length *= 2
    _PLANS[key] = (rev, stages)
    return rev, stages


def _ntt(a, mod, root, invert=False):
    size = len(a)
    rev, stages = _plan(size, mod, root, invert)
    a = a[rev]
    for length, w in stages:
        a = a.reshape(-1, length)
        u = a[:, :length // 2].copy()
        v = a[:, length // 2:] * w % mod
        a[:, :length // 2] = (u + v) % mod
        a[:, length // 2:] = (u - v) % mod
        a = a.reshape(size)
    if invert:
        a = a * pow(size, mod - 2, mod) % mod
    return a


def _convolution(a, b):
    """Exact convolution of a and b, reduced modulo 10^9."""
    size = 1
    while size < len(a) + len(b) - 1:
        size *= 2
    residues = []
    for mod, root in NTT_PRIMES:
        fa = _ntt(np.pad(a % mod, (0, size - len(a))), mod, root)
        fb = _ntt(np.pad(b % mod, (0, size - len(b))), mod, root)
        fc = _ntt(fa * fb % mod, mod, root, invert=True)
        residues.append(fc[:len(a) + len(b) - 1])
    m1, m2, m3 = (p for p, _ in NTT_PRIMES)
    inv12 = pow(m1, -1, m2)
    inv123 = pow(m1 * m2, -1, m3)
    out = np.empty(len(a) + len(b) - 1, dtype=np.int64)
    for i in range(len(out)):
        r1 = int(residues[0][i])
        r2 = int(residues[1][i])
        r3 = int(residues[2][i])
        t2 = (r2 - r1) * inv12 % m2
        t3 = (r3 - r1 - m1 * t2) * inv123 % m3
        out[i] = (r1 + m1 * t2 + m1 * m2 * t3) % MOD_OUT
    return out


def _cyclic_multiply(a, b):
    k = len(a)
    c = _convolution(a, b)
    out = c[:k].copy()
    if len(c) > k:
        out[:len(c) - k] = (out[:len(c) - k] + c[k:]) % MOD_OUT
    return out


def divisors(n):
    divs = [1]
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            exponent = 0
            while m % d == 0:
                m //= d
                exponent += 1
            divs = [x * d ** i for x in divs for i in range(exponent + 1)]
        d += 1 if d == 2 else 2
    if m > 1:
        divs = divs + [x * m for x in divs]
    return divs


def Seq(n, k):
    base = np.zeros(k, dtype=np.int64)
    for d in divisors(n):
        base[d % k] += 1
    result = np.zeros(k, dtype=np.int64)
    result[0] = 1
    exponent = n
    while exponent:
        if exponent & 1:
            result = _cyclic_multiply(result, base)
        exponent >>= 1
        if exponent:
            base = _cyclic_multiply(base, base)
    return int(result[(-n) % k])


def solve():
    return Seq(1234567898765, 4321)


if __name__ == "__main__":
    print(solve())

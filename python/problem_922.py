"""Problem 922: Count ordered tuples of staircases won by Right in the any-length move game.
Approach: A staircase (a,b,k) has combinatorial-game value (b-a) plus the nimber
*(k-1) (verified against brute-force play for small parameters and both given
examples).  Hence a tuple is won by Right, moving first, iff the sum of the
(b-a) terms is positive, or it is zero and the xor of the (k-1) terms is nonzero.
The distribution of (sum, xor) over ordered tuples is obtained by a Walsh-Hadamard
transform over the xor coordinate combined with polynomial powers for the sum
coordinate, with convolutions done modulo 10^9+7 by FFT with coefficient splitting.
Answer: 858945298
Link: https://projecteuler.net/problem=922
"""
import numpy as np

MOD = 1_000_000_007


def _convolution_mod(a, b):
    """Convolution of arrays with entries in [0, MOD), returned modulo MOD."""
    n = 1
    while n < len(a) + len(b) - 1:
        n *= 2
    a_lo = (a & 0x7FFF).astype(float)
    a_hi = (a >> 15).astype(float)
    b_lo = (b & 0x7FFF).astype(float)
    b_hi = (b >> 15).astype(float)
    fa_lo, fa_hi = np.fft.rfft(a_lo, n), np.fft.rfft(a_hi, n)
    fb_lo, fb_hi = np.fft.rfft(b_lo, n), np.fft.rfft(b_hi, n)
    parts = [
        np.fft.irfft(fa_lo * fb_lo, n),
        np.fft.irfft(fa_lo * fb_hi + fa_hi * fb_lo, n),
        np.fft.irfft(fa_hi * fb_hi, n),
    ]
    out_len = len(a) + len(b) - 1
    result = np.zeros(out_len, dtype=np.int64)
    for shift, part in zip((0, 15, 30), parts):
        vals = np.rint(part[:out_len]).astype(np.int64) % MOD
        result = (result + vals * pow(1 << shift, 1, MOD)) % MOD
    return result


def _poly_power_mod(poly, exponent):
    result = np.array([1], dtype=np.int64)
    base = poly % MOD
    while exponent:
        if exponent & 1:
            result = _convolution_mod(result, base)
        exponent >>= 1
        if exponent:
            base = _convolution_mod(base, base)
    return result


def _count(m, w):
    # dist[v_offset, g] = number of staircases with b-a = v and k-1 = g.
    v_min = -(w - 3)
    width = 2 * (w - 3) + 1
    xor_size = 1
    while xor_size <= w - 3:
        xor_size *= 2
    dist = np.zeros((width, xor_size), dtype=np.int64)
    for a in range(1, w):
        for b in range(1, w):
            for k in range(1, w):
                if a + b + k <= w:
                    dist[b - a - v_min, k - 1] += 1
    # Walsh-Hadamard transform over the xor coordinate: for each character s,
    # P_s(y) = sum_{v,g} (-1)^{popcount(s&g)} dist[v,g] y^v; raise to power m.
    transformed = np.zeros((xor_size, m * (width - 1) + 1), dtype=np.int64)
    for s in range(xor_size):
        signs = np.array(
            [1 if bin(s & g).count("1") % 2 == 0 else MOD - 1 for g in range(xor_size)],
            dtype=np.int64,
        )
        poly = (dist @ signs) % MOD
        power = _poly_power_mod(poly, m)
        transformed[s, : len(power)] = power
    # Inverse transform (same butterfly, then divide by xor_size).
    h = transformed.copy()
    step = 1
    while step < xor_size:
        for i in range(0, xor_size, 2 * step):
            u = h[i : i + step].copy()
            v = h[i + step : i + 2 * step].copy()
            h[i : i + step] = (u + v) % MOD
            h[i + step : i + 2 * step] = (u - v) % MOD
        step *= 2
    h = h * pow(xor_size, MOD - 2, MOD) % MOD
    # h[x, index] counts tuples with xor x and sum V = index + m*v_min.
    total = 0
    for index in range(h.shape[1]):
        V = index + m * v_min
        if V > 0:
            total = (total + int(h[:, index].sum())) % MOD
        elif V == 0:
            total = (total + int(h[1:, index].sum())) % MOD
    return total


def solve():
    return _count(8, 64)


if __name__ == "__main__":
    print(solve())

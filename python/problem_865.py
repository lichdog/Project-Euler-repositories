"""Project Euler 865: Triplicate Numbers.
https://projecteuler.net/problem=865

Summary: count triplicate numbers below 10^10000 modulo 998244353.
Approach: deleting three equal adjacent digits is the word problem in the
free product of ten copies of Z/3.  Excursions from a stack node with nine
available new digits have generating function F=1+9uF^3 (u marks three
digits), whose coefficients are Fuss-Catalan numbers
9^k(3k)!/(k!(2k+1)!).  With ten digits at the root the generating function
is A=9F/(10-F); triplicate numbers of length 3k are 9/10 of its coefficient
(first digit nonzero).  Series division is O(N^2) with numpy dot products
split into 15-bit halves to stay exact in int64.  This reproduces T(6)=261
and T(30)=5576195181577716 (checked modulo the prime in development).
Answer: 761181918
"""

import numpy as np

MOD = 998_244_353


def triplicate_mod(n):
    max_k = n // 3
    f = [0] * (max_k + 1)
    f[0] = 1
    for k in range(max_k):
        num = 9 * (3 * k + 1) * (3 * k + 2) * (3 * k + 3)
        den = (k + 1) * (2 * k + 2) * (2 * k + 3)
        f[k + 1] = f[k] * (num % MOD) % MOD * pow(den, MOD - 2, MOD) % MOD
    f_np = np.array(f, dtype=np.int64)
    f_lo = f_np & 0x7FFF
    f_hi = f_np >> 15
    a = np.zeros(max_k + 1, dtype=np.int64)
    a[0] = 1
    a_lo = np.zeros(max_k + 1, dtype=np.int64)
    a_hi = np.zeros(max_k + 1, dtype=np.int64)
    a_lo[0] = 1
    inv9 = pow(9, MOD - 2, MOD)
    for k in range(1, max_k + 1):
        # sum_{i=1}^k f_i a_{k-i}, split into 15-bit halves
        fv_lo, fv_hi = f_lo[1:k + 1], f_hi[1:k + 1]
        av_lo, av_hi = a_lo[k - 1::-1], a_hi[k - 1::-1]
        s = (int(np.dot(fv_lo, av_lo))
             + (int(np.dot(fv_lo, av_hi)) + int(np.dot(fv_hi, av_lo))) * (1 << 15)
             + int(np.dot(fv_hi, av_hi)) * (1 << 30))
        a[k] = (9 * f[k] + s) % MOD * inv9 % MOD
        a_lo[k] = a[k] & 0x7FFF
        a_hi[k] = a[k] >> 15
    return int(a[1:].sum() % MOD) * 9 % MOD * pow(10, MOD - 2, MOD) % MOD


def solve():
    assert triplicate_mod(6) == 261
    assert triplicate_mod(30) == 5576195181577716 % MOD
    ans = triplicate_mod(10_000)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

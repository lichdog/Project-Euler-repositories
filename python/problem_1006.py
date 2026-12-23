"""Problem 1006: Sum of squares of the length-k Fibonacci subwords,
interpreted as decimal numbers, for k = 10^18 modulo 101001001.

Approach: Let w be the limiting Fibonacci word (S_0=0, S_1=01,
S_n=S_{n-1}S_{n-2}), let L_n=|S_n| (1,2,3,5,...), and choose j with
L_j <= k+1 < L_{j+1}, r=k+1-L_j.  The k+1 distinct length-k factors
occur at the starting positions

    R(k) = [0, L_j)  union  [L_{j+1}-r, L_{j+1}).

Indeed this is true for k=1, and R(k+1)=R(k) union {s} with
s=L_{j+1}-r-1.  Length-(k+1) factors at positions in R(k) are distinct
because their length-k prefixes are.  The length-k factor at s ends at
position L_{j+2}-2, so it is a suffix of the central palindrome
S_{j+2} with its last two letters removed; hence it equals the reverse
of the length-k prefix of w.  The unique occurrence of that factor in
R(k) is at t=L_{j-1}-1-r, ending at L_{j+1}-2 by the same palindrome
property for S_{j+1}.  The following letters at t and s are the first
letters of the last two letters of S_{j+1} and S_{j+2}, which are
opposite (standard words end alternately in 01 and 10), so the new
length-(k+1) factor is different from all the others.  Since there are
exactly k+1 factors, R(k) gives all of them.

It remains to sum V_s^2 over each of the two intervals in R(k), where
V_s is the decimal value of w[s:s+k].  Since
V_{s+1}=10 V_s - w[s] 10^k + w[s+k], for an interval of length Len
starting at l, writing A=w[l:l+Len], B=w[l+k:l+k+Len] and U_t(X) for
the value of the length-t prefix of X, we need
sum_t 10^t U_t(X), sum_t U_t(X)^2 and sum_t U_t(A)U_t(B).
These are expressed through val(X) (decimal value), rev(X)
(sum x_i 10^i) and S(X,Y)=sum_{i,j} x_i y_j 10^|i-j| by

    sum_t 10^t U_t(X)   = (10^Len val(X) - 10 rev(X)) / 99,
    sum_t U_t(X)^2      = (val(X)^2 - S(X,X)) / 99,
    sum_t U_t(A)U_t(B)  = (val(A)val(B) - S(A,B)) / 99,

all modulo the prime 101001001 (division by 99 is legitimate there).

Finally S(X,Y) for substrings X,Y of w is computed by decomposing X
and Y into aligned standard blocks S_n (O(log k) pieces each) and
summing G(m,n,s)=sum_{i,j} x_i y_j 10^|i-j+s| over pairs of pieces.
If the shift s separates the index ranges, G factorises through
val/rev of the blocks; otherwise the larger block is split into its
two standard halves and the computation recurses with memoisation.
The examples Psi(3)=20302 and Psi(10) mod 101001001=10699667 are
asserted.
Answer: 62418970
Link: https://projecteuler.net/problem=1006
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)

MOD = 101001001

L = [1, 2]
while L[-1] < 4 * 10**18:
    L.append(L[-1] + L[-2])

val = [0] * len(L)
rev = [0] * len(L)
val[1] = 1
rev[1] = 10
for n in range(2, len(L)):
    val[n] = (val[n - 1] * pow(10, L[n - 2], MOD) + val[n - 2]) % MOD
    rev[n] = (rev[n - 1] + pow(10, L[n - 1], MOD) * rev[n - 2]) % MOD
inv10pow = [pow(pow(10, L[n] - 1, MOD), MOD - 2, MOD) for n in range(len(L))]


def char_at(pos):
    n = 0
    while L[n] <= pos:
        n += 1
    while n >= 2:
        if pos < L[n - 1]:
            n = n - 1
        else:
            pos -= L[n - 1]
            n = n - 2
    return 0 if n == 0 else pos


def pieces(start, length):
    """Decompose w[start:start+length] into aligned standard blocks.

    Returns (offset, length, n) pieces equal to S_n, except n=-1
    for the single letter "1" (S_0="0" is n=0).
    """
    res = []
    n = 0
    while L[n] < start + length:
        n += 1
    stack = [(0, n)]
    while stack:
        pos, n = stack.pop()
        if pos + L[n] <= start or pos >= start + length:
            continue
        if start <= pos and pos + L[n] <= start + length:
            res.append((pos - start, L[n], n))
            continue
        if n < 2:
            for p in range(max(pos, start), min(pos + L[n], start + length)):
                res.append((p - start, 1, 0 if char_at(p) == 0 else -1))
            continue
        stack.append((pos + L[n - 1], n - 2))
        stack.append((pos, n - 1))
    res.sort()
    return res


def substring_val_rev(start, length):
    v = 0
    r = 0
    for off, ln, n in pieces(start, length):
        pv, pr = (1, 1) if n == -1 else (val[n], rev[n])
        v = (v + pv * pow(10, length - off - ln, MOD)) % MOD
        r = (r + pr * pow(10, off, MOD)) % MOD
    return v, r


@lru_cache(maxsize=None)
def G(m, n, s):
    """sum_{i,j} x_i y_j 10^|i-j+s| for x=S_m, y=S_n (m or n=-1 means "1")."""
    lx = 1 if m == -1 else L[m]
    ly = 1 if n == -1 else L[n]
    vm = 1 if m == -1 else val[m]
    rm = 1 if m == -1 else rev[m]
    vn = 1 if n == -1 else val[n]
    rn = 1 if n == -1 else rev[n]
    if s >= ly:
        inv = 1 if n == -1 else inv10pow[n]
        return pow(10, s, MOD) * rm % MOD * vn % MOD * inv % MOD
    if s <= -lx:
        inv = 1 if m == -1 else inv10pow[m]
        return pow(10, -s, MOD) * vm % MOD * inv % MOD * rn % MOD
    if lx == 1 and ly == 1:
        return vm * vn * pow(10, abs(s), MOD) % MOD
    if lx >= ly:
        if m == 1:
            return (G(0, n, s) + G(-1, n, s + 1)) % MOD
        return (G(m - 1, n, s) + G(m - 2, n, s + L[m - 1])) % MOD
    if n == 1:
        return (G(m, 0, s) + G(m, -1, s - 1)) % MOD
    return (G(m, n - 1, s) + G(m, n - 2, s - L[n - 1])) % MOD


def S_pair(start_x, len_x, start_y, len_y):
    total = 0
    for ox, _, nx in pieces(start_x, len_x):
        for oy, _, ny in pieces(start_y, len_y):
            total = (total + G(nx, ny, ox - oy)) % MOD
    return total


def psi(k):
    j = 0
    while L[j + 1] <= k + 1:
        j += 1
    r = k + 1 - L[j]
    intervals = [(0, L[j])]
    if r:
        intervals.append((L[j + 1] - r, r))
    pow10k = pow(10, k, MOD)
    pow100k = pow(100, k, MOD)
    inv99 = pow(99, MOD - 2, MOD)
    total = 0
    for start, length in intervals:
        x, _ = substring_val_rev(start, k)
        va, ra = substring_val_rev(start, length)
        vb, rb = substring_val_rev(start + k, length)
        saa = S_pair(start, length, start, length)
        sbb = S_pair(start + k, length, start + k, length)
        sab = S_pair(start, length, start + k, length)
        s1a = (pow(10, length, MOD) * va - 10 * ra) * inv99 % MOD
        s1b = (pow(10, length, MOD) * vb - 10 * rb) * inv99 % MOD
        s2a = (va * va - saa) * inv99 % MOD
        s2b = (vb * vb - sbb) * inv99 % MOD
        cross = (va * vb - sab) * inv99 % MOD
        p = (-pow10k * s1a + s1b) % MOD
        q = (pow100k * s2a - 2 * pow10k * cross + s2b) % MOD
        geom = (pow(100, length, MOD) - 1) * inv99 % MOD
        total = (total + x * x % MOD * geom + 2 * x * p + q) % MOD
    return total


def solve():
    assert psi(3) == 20302
    assert psi(10) == 10699667
    return psi(10**18)


if __name__ == "__main__":
    print(solve())

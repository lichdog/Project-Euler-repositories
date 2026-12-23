"""2-adic valuation of a central-binomial partial sum.

https://projecteuler.net/problem=792

Approach: put b_k = (-2)^k * C(2k, k), so 3*S(n) + 4 = 1 + 3*sum_{k<=n}
b_k.  The series sum b_k converges 2-adically (v2(b_k) = k + s2(k),
where s2 is the binary digit sum) to a square root of 1/9; modulo 8 it
is 5, so it equals -1/3, not 1/3.  Hence, 2-adically,
3*S(n) + 4 = -3 * sum_{k>n} b_k, and u(n) is the 2-adic valuation of
that tail.  Factor out b_{n+1}: the ratio b_{k+1}/b_k = -4(2k+1)/(k+1)
has odd part -(2k+1)/odd_part(k+1), so the tail divided by b_{n+1} is
a 2-adic number computable modulo 2^160 from about a hundred ratios
(later terms have valuation exceeding the working precision; the
batch-inversion trick evaluates all the odd parts at once).  Then
u(n) = v2(b_{n+1}) + v2(tail / b_{n+1}), and U(10^4) sums u(m^3).

Answer: 2500500025183626
"""


def u(n: int, L: int = 96, S: int = 64) -> int:
    """v2(3*S(n) + 4), computed from the 2-adic tail."""
    mod = 1 << (S + L)
    mask = mod - 1
    k0 = n + 1
    s = bin(k0).count("1")
    v0 = k0 + s  # v2(b_{n+1})
    T = L + s + 5
    nums = [1] * (T + 1)
    dens = [1] * (T + 1)
    es = [0] * (T + 1)
    for t in range(T):
        k = k0 + t
        es[t] = (k + bin(k).count("1")) - v0
        nums[t + 1] = nums[t] * (-(2 * k + 1)) & mask
        m = k + 1
        while m & 1 == 0:
            m >>= 1
        dens[t + 1] = dens[t] * m & mask
    es[T] = (k0 + T + bin(k0 + T).count("1")) - v0
    # Batch-invert the denominators modulo 2^(S+L).
    pref = [1] * (T + 2)
    for i in range(T + 1):
        pref[i + 1] = pref[i] * dens[i] & mask
    inv = pow(pref[T + 1], -1, mod)
    inv_dens = [1] * (T + 1)
    for i in range(T, -1, -1):
        inv_dens[i] = inv * pref[i] & mask
        inv = inv * dens[i] & mask
    total = 0
    for t in range(T + 1):
        e = es[t]
        if e < L:
            odd = nums[t] * inv_dens[t] & mask
            total = (total + (odd << (e + S))) & mask
    v = (total & -total).bit_length() - 1
    assert v < S + L - 5  # valuation is well inside the precision
    return v0 + v - S


def U(N: int) -> int:
    return sum(u(m**3) for m in range(1, N + 1))


def solve() -> int:
    ans = U(10**4)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

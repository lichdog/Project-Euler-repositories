"""Problem 1024: Tip the Scales.

Stones of superincreasing weights are placed one at a time, each on
either side of a balance; F(n, t) counts the orders and side choices
for which the balance tips exactly t times.  Find F(12341234, 12340000)
modulo 10^9+7.  (Statement reconstructed from the staging report in
~/workspace/euler-901-1024/reports/1013-1024.md; the official page
returned HTTP 403 in this session.)

Approach: The sign of the balance is always set by the heaviest stone
placed so far, so a tip occurs exactly when a record-weight stone
lands on the opposite side from the previous record.  If an ordering
of the n stones has k records (left-to-right maxima), which happens
for c(n, k) orders (unsigned Stirling numbers of the first kind), the
side choices giving t tips number 2^(n-k+1) * C(k-1, t): choose which
t of the k-1 later records switch side, the side of the first record,
and the sides of the n-k non-record stones.  Hence, with j = n-k,
F(n, t) = sum_j c(n, n-j) 2^(j+1) C(n-j-1, t), where only
j <= n-1-t = 1233 contributes.  Now c(n, n-j) = e_j(1, ..., n-1), the
elementary symmetric function, obtained from the power sums
p_s = sum_{m<n} m^s by Newton's identities.  The power sums are
computed for s <= 1233 from Stirling numbers of the second kind via
sum_m m^s = sum_k S(s, k) (n)_{k+1}/(k+1), all modulo 10^9+7.  The
binomial coefficients C(n-j-1, t) are iterated from C(n-1, n-1-t) by
the ratio (n-j-1-t)/(n-j-1).  The script asserts the examples
F(3,0)=30, F(3,1)=16, F(3,2)=2 and F(5,1)=1488; the same formula was
also checked against brute force over all orders and sides for n<=7
during development.
Answer: 198451389
Link: https://projecteuler.net/problem=1024
"""

MOD = 10**9 + 7


def F(n, t):
    """Number of orders/side choices of n superincreasing stones with
    exactly t tips, modulo MOD."""
    if t < 0 or t >= n:
        return 0
    J = n - 1 - t  # largest j = n - k that can contribute
    N = n - 1

    inv = [0] * (J + 3)
    for i in range(1, J + 3):
        inv[i] = pow(i, MOD - 2, MOD)

    # fall[k] = (N+1)_k = (N+1) N ... (N+2-k), modulo MOD.
    fall = [1] * (J + 2)
    for k in range(1, J + 2):
        fall[k] = fall[k - 1] * ((N + 2 - k) % MOD) % MOD

    # Power sums p[s] = sum_{m=1}^{N} m^s for s = 0..J, using Stirling
    # numbers of the second kind S(s, k) built row by row and
    # sum_m (m)_k = (N+1)_{k+1} / (k+1).
    p = [0] * (J + 1)
    stirling = [0] * (J + 1)
    stirling[0] = 1  # row s = 0
    for s in range(J + 1):
        if s > 0:
            for k in range(min(s, J), 0, -1):
                stirling[k] = (k * stirling[k] + stirling[k - 1]) % MOD
            stirling[0] = 0
        if s == 0:
            p[s] = N % MOD
        else:
            total = 0
            for k in range(1, min(s, J) + 1):
                if stirling[k]:
                    total = (total + stirling[k] * fall[k + 1] % MOD
                             * inv[k + 1]) % MOD
            p[s] = total

    # e[j] = e_j(1, ..., N) = c(n, n-j) by Newton's identities:
    # j e_j = sum_{s=1}^{j} (-1)^(s-1) e_{j-s} p_s.
    e = [0] * (J + 1)
    e[0] = 1
    for j in range(1, J + 1):
        total = 0
        for s in range(1, j + 1):
            term = e[j - s] * p[s] % MOD
            total = total + term if s % 2 == 1 else total - term
        e[j] = total % MOD * inv[j] % MOD

    # binom = C(n-1, t) = C(n-1, J), then step j upward.
    binom = 1
    for i in range(1, J + 1):
        binom = binom * ((n - i) % MOD) % MOD * inv[i] % MOD

    ans = 0
    pow2 = 2  # 2^(j+1)
    for j in range(J + 1):
        # binom = C(n-j-1, t) here
        ans = (ans + e[j] * pow2 % MOD * binom) % MOD
        pow2 = pow2 * 2 % MOD
        if j < J:
            # C(n-j-2, t) / C(n-j-1, t) = (n-j-1-t) / (n-j-1) = (J-j)/(n-j-1)
            binom = binom * (J - j) % MOD * pow(n - j - 1, MOD - 2, MOD) % MOD
    return ans


def solve():
    assert F(3, 0) == 30
    assert F(3, 1) == 16
    assert F(3, 2) == 2
    assert F(5, 1) == 1488
    return F(12341234, 12340000)


if __name__ == "__main__":
    print(solve())

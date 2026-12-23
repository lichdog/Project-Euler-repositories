"""Problem 969: Sum of the integer coefficients in the polynomial in alpha = H(1) giving the expected kangaroo hops H(n), summed to n = 10^18.
Approach: Writing H(n) as a sum of Irwin-Hall probabilities and summing over the number of hops gives H(n) = sum_j (-1)^j (n-j)^j / j! * alpha^(n-j). The coefficient is an integer exactly when M_j divides k = n-j, where M_j is the least integer with j! | M_j^j; only j <= 52 can occur for n <= 10^18. Each fixed j then contributes a Faulhaber power sum, evaluated modulo 10^9+7 by Lagrange interpolation.
Answer: 412543690
Link: https://projecteuler.net/problem=969
"""
MOD = 10**9 + 7
N = 10**18


def _power_sum(j, t):
    """Return sum_{u=0}^{t} u^j modulo MOD for large t, small j."""
    if t < 0:
        return 0
    # Values at 0..j+1, then Lagrange interpolation at t (degree j+1).
    ys = [0] * (j + 2)
    running = 0
    for i in range(j + 2):
        running = (running + pow(i, j, MOD)) % MOD
        ys[i] = running
    if t < len(ys):
        return ys[t]
    m = j + 1  # degree; points 0..m
    # Prefix/suffix products of (t - i).
    pre = [1] * (m + 2)
    for i in range(m + 1):
        pre[i + 1] = pre[i] * ((t - i) % MOD) % MOD
    suf = [1] * (m + 2)
    for i in range(m, -1, -1):
        suf[i] = suf[i + 1] * ((t - i) % MOD) % MOD
    factorials = [1] * (m + 2)
    for i in range(1, m + 2):
        factorials[i] = factorials[i - 1] * i % MOD
    total = 0
    for i in range(m + 1):
        numerator = pre[i] * suf[i + 1] % MOD
        denominator = factorials[i] * factorials[m - i] % MOD
        term = ys[i] * numerator % MOD * pow(denominator, MOD - 2, MOD) % MOD
        if (m - i) % 2:
            total -= term
        else:
            total += term
    return total % MOD


def _least_multiple(j):
    """Least M with j! dividing M^j (M_0 = 1)."""
    if j == 0:
        return 1
    # Sieve smallest prime factors up to j.
    spf = list(range(j + 1))
    for i in range(2, int(j**0.5) + 1):
        if spf[i] == i:
            for multiple in range(i * i, j + 1, i):
                if spf[multiple] == multiple:
                    spf[multiple] = i
    result = 1
    for p in range(2, j + 1):
        if spf[p] != p:
            continue
        # Exponent of p in j! by Legendre's formula.
        exponent = 0
        power = p
        while power <= j:
            exponent += j // power
            if power > j // p:
                break
            power *= p
        need = -(-exponent // j)  # ceil(exponent / j)
        result *= p**need
    return result


def solve():
    total = -1  # exclude the n = 0 term counted at j = k = 0
    j = 0
    while True:
        m_j = _least_multiple(j)
        if j > 0 and m_j > N:
            # For larger j, M_j only grows (it is divisible by every prime
            # in (j/2, j]), so no further terms can occur.
            if j > 60:
                break
        # k = n - j ranges over multiples of M_j with j + k <= N, k >= 0,
        # and n = j + k >= 1. Term: (-1)^j k^j / j!.
        t_max = (N - j) // m_j
        if t_max >= 0:
            power_sum = _power_sum(j, t_max)
            term = pow(m_j % MOD, j, MOD) * power_sum % MOD
            factorial_j = 1
            for i in range(2, j + 1):
                factorial_j = factorial_j * i % MOD
            term = term * pow(factorial_j, MOD - 2, MOD) % MOD
            if j % 2:
                total -= term
            else:
                total += term
        j += 1
        if j > 200:
            break
    return total % MOD


if __name__ == "__main__":
    print(solve())

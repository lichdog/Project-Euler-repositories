"""Problem 428: Number of necklace triplets (a, b, c) with b <= 10^9.
https://projecteuler.net/problem=428
Approach: A Steiner chain between the two circles forces sin(pi/k)^2 = ac/((a+b)(b+c)), which is rational only for k = 3, 4, 6; counting the resulting divisor equations over b reduces to Dirichlet convolutions with squarefree-supported weights plus one character sum evaluated by a Min_25 sieve.
"""
from fractions import Fraction
from math import isqrt
import numpy as np


def _mobius_primes(limit):
    mu = [1] * (limit + 1)
    primes = []
    composite = [False] * (limit + 1)
    for i in range(2, limit + 1):
        if not composite[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > limit:
                break
            composite[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu, primes


class _Tables:
    """Values of floor(N/i) with divisor summatory and squarefree counts."""

    def __init__(self, n):
        self.n = n
        vals = []
        i = 1
        while i <= n:
            q = n // i
            vals.append(q)
            i = n // q + 1
        self.vals = np.array(sorted(set(vals)), dtype=np.int64)
        self.index = {int(v): i for i, v in enumerate(self.vals)}
        root = isqrt(n)
        self.mu, self.primes = _mobius_primes(root + 1)
        self.divisor_sum = self._divisor_sums(root)
        self.squarefree, self.odd_squarefree = self._squarefree_counts(root)
        self._build_weights()

    def _divisor_sums(self, root):
        vals = self.vals
        result = np.zeros(len(vals), dtype=np.int64)
        tau = np.zeros(root + 1, dtype=np.int64)
        for d in range(1, root + 1):
            tau[d::d] += 1
        prefix = np.cumsum(tau)
        small = vals <= root
        result[small] = prefix[vals[small]]
        large_idx = np.flatnonzero(~small)
        large = vals[large_idx]
        partial = np.zeros(len(large), dtype=np.int64)
        for i in range(1, root + 1):
            idx = np.searchsorted(large, i * i)
            if idx < len(large):
                partial[idx:] += large[idx:] // i
        roots = np.array([isqrt(int(v)) for v in large], dtype=np.int64)
        result[large_idx] = 2 * partial - roots * roots
        return result

    def _squarefree_counts(self, root):
        vals = self.vals
        squarefree = np.zeros(len(vals), dtype=np.int64)
        odd_squarefree = np.zeros(len(vals), dtype=np.int64)
        for k in range(1, root + 1):
            if self.mu[k] == 0:
                continue
            idx = np.searchsorted(vals, k * k)
            if idx >= len(vals):
                break
            squarefree[idx:] += self.mu[k] * (vals[idx:] // (k * k))
            if k % 2:
                odd_squarefree[idx:] += self.mu[k] * ((vals[idx:] // (k * k) + 1) // 2)
        return squarefree, odd_squarefree

    def _build_weights(self):
        # ub3(x) = 3 * sum of u_b(d) for d <= x, where u_b is the
        # squarefree-supported weight for d(12 b^2) / 6; uc3 is the
        # analogous weight for d(4 m^2) / 3 with 3 not dividing m.
        vals, index = self.vals, self.index
        q_not3 = np.zeros(len(vals), dtype=np.int64)
        for i, v in enumerate(vals):
            v = int(v)
            q_not3[i] = self.squarefree[i] - (q_not3[index[v // 3]] if v >= 3 else 0)
        odd_not3 = np.zeros(len(vals), dtype=np.int64)
        for i, v in enumerate(vals):
            v = int(v)
            odd_not3[i] = self.odd_squarefree[i] - (odd_not3[index[v // 3]] if v >= 3 else 0)
        ub3 = np.array([
            3 * q_not3[i] - 4 * (odd_not3[index[int(v) // 2]] if v >= 2 else 0)
            for i, v in enumerate(vals)
        ], dtype=np.int64)
        self.ub3 = ub3
        self.uc3 = np.array([
            ub3[i] - 2 * (ub3[index[int(v) // 3]] if v >= 3 else 0) + (ub3[index[int(v) // 9]] if v >= 9 else 0)
            for i, v in enumerate(vals)
        ], dtype=np.int64)

    def dirichlet_sum(self, x, weight):
        """Sum_{d<=x} u(d) D(x/d) given prefix sums of u in `weight`."""
        index = self.index
        total = 0
        left = 1
        while left <= x:
            q = x // left
            right = x // q
            w_right = int(weight[index[right]])
            w_left = int(weight[index[left - 1]]) if left > 1 else 0
            total += (w_right - w_left) * int(self.divisor_sum[index[q]])
            left = right + 1
        return total

    def summatory_character(self):
        """Sum_{m<=N} chi(m) prod_{p=1 mod 3} (2 e_p(m) + 1), Min_25 sieve.

        The summand is multiplicative, zero when 3 | m, with value
        2e+1 at p^e for p = 1 (mod 3) and (-1)^e for p = 2 (mod 3).
        """
        n, vals, index, primes = self.n, self.vals, self.index, self.primes
        count = vals - 1
        chi_sum = np.array([(1 if v % 3 == 1 else 0) - 1 for v in vals], dtype=np.int64)
        for p in primes:
            if p * p > n:
                break
            idx = np.searchsorted(vals, p * p)
            q_idx = np.searchsorted(vals, vals[idx:] // p)
            p_idx = index[p - 1]
            count[idx:] -= count[q_idx] - count[p_idx]
            chi = 0 if p == 3 else (1 if p % 3 == 1 else -1)
            if chi:
                chi_sum[idx:] -= chi * (chi_sum[q_idx] - chi_sum[p_idx])
        prime_sum = count + 2 * chi_sum - (vals >= 3)

        def recurse(m, s):
            if m <= 1:
                return 1
            if s < len(primes):
                if m < primes[s]:
                    return 1
                subtract = prime_sum[index[primes[s] - 1]]
            else:
                if m <= primes[-1]:
                    return 1
                subtract = prime_sum[index[primes[-1]]]
            result = 1 + int(prime_sum[index[m]]) - int(subtract)
            i = s
            while i < len(primes) and primes[i] * primes[i] <= m:
                p = primes[i]
                if p != 3:
                    pe, e, mod = p, 1, p % 3
                    while pe <= m:
                        h = 2 * e + 1 if mod == 1 else (1 if e % 2 == 0 else -1)
                        if e >= 2:
                            result += h
                        sub = recurse(m // pe, i + 1) - 1
                        if sub:
                            result += h * sub
                        if pe > m // p:
                            break
                        pe *= p
                        e += 1
                i += 1
            return result

        return recurse(n, 0)


def solve(n=10 ** 9):
    tables = _Tables(n)
    # sum_b d(2 b^2) = 2 * sum_b h_a(b), h_a = u_a * 1 convolution form
    sum_a = tables.dirichlet_sum(n, tables.odd_squarefree)
    # sum_b d(12 b^2) = 6 * sum_b h_b(b) = 2 * (scaled Dirichlet sum)
    sum_b_scaled = tables.dirichlet_sum(n, tables.ub3)
    # sum_b g(b), the k = 6 contribution, split by the power of 3 in b
    g_total = Fraction(0)
    power = 1
    t = 0
    while power <= n:
        x = n // power
        p_t = tables.dirichlet_sum(x, tables.uc3)
        g_total += (Fraction(1, 2) if t == 0 else (2 * t - 1)) * p_t
        power *= 3
        t += 1
    g_total -= Fraction(tables.summatory_character(), 2)
    total = 2 * sum_a + 2 * sum_b_scaled + g_total
    assert total.denominator == 1
    return int(total)


if __name__ == "__main__":
    print(solve())

"""Problem 541: M(137), the largest n whose harmonic number denominator is not divisible by 137.
https://projecteuler.net/problem=541
Approach: Writing n=pq+r gives H_n = S(q,r) + H_q/p with S(q,r) p-integral, so v_p(H_n)>=0 iff v_p(H_q)>=1 and M(p)=p*Qmax+p-1 where Qmax is the largest q with v_p(H_q)>=1.  Such q form a tree under q -> pq+r; it is searched depth-first carrying H_q as a p-adic residue, where S(q,r) is evaluated by expanding the block sums in powers of p (power sums via Stirling numbers) and the final partial block similarly.  Precision is doubled and the search repeated if it ever runs out.
"""
from math import comb, factorial


class _PadicHarmonicTree:
    def __init__(self, p, precision):
        self.p = p
        self.precision = precision
        mod = p**precision
        self.mod = mod
        # A[s] = sum_{a=1}^{p-1} a^{-s} and pref[r][s] = sum_{a=1}^r a^{-s},
        # modulo p^precision.
        self.A = [0] * (precision + 1)
        self.pref = [[0] * (precision + 1) for _ in range(p)]
        for a in range(1, p):
            inv = pow(a, -1, mod)
            power = 1
            for s in range(1, precision + 1):
                power = power * inv % mod
                self.A[s] = (self.A[s] + power) % mod
                self.pref[a][s] = (self.pref[a - 1][s] + power) % mod
        # coeff[t][s] = S(t,s) * s! for power sums sum_{j<q} j^t.
        stirling = [[0] * (precision + 1) for _ in range(precision + 1)]
        stirling[0][0] = 1
        for t in range(1, precision + 1):
            for s in range(1, t + 1):
                stirling[t][s] = s * stirling[t - 1][s] + stirling[t - 1][s - 1]
        self.coeff = [
            [stirling[t][s] * factorial(s) % mod for s in range(precision + 1)]
            for t in range(precision + 1)
        ]

    def _block_sum(self, q, K):
        """Sum_{j<q} sum_{a=1}^{p-1} 1/(a+jp) modulo p^K."""
        p = self.p
        mod = p**K
        if q == 0 or K == 0:
            return 0
        binom_mod = [0] * (K + 2)
        for m in range(1, K + 2):
            if q >= m:
                binom_mod[m] = comb(q, m) % mod
        result = 0
        for t in range(K):
            mod_t = p ** (K - t)
            # sum_{j<q} j^t = sum_s S(t,s) s! C(q, s+1)
            power_sum = (
                sum(self.coeff[t][s] * binom_mod[s + 1] for s in range(t + 1))
                % mod_t
            )
            term = pow(-p, t, mod) * (self.A[t + 1] % mod_t) * power_sum % mod
            result = (result + term) % mod
        return result

    def _s_values(self, q, K):
        """S(q,r) for r=0..p-1 modulo p^K, the p-integral part of H_{pq+r}."""
        p = self.p
        mod = p**K
        block = self._block_sum(q, K)
        values = []
        for r in range(p):
            # sum_{a<=r} 1/(a+pq) expanded in powers of pq
            partial = 0
            power = 1
            for t in range(K):
                partial = (
                    partial + power * (self.pref[r][t + 1] % (p ** (K - t)))
                ) % mod
                power = power * (-p * q) % mod
            values.append((block + partial) % mod)
        return values

    def max_q(self):
        """Largest q with v_p(H_q) >= 1, or None if precision runs out."""
        p = self.p
        # Stack entries: (q, H_q modulo p^prec, prec).  H_0 = 0 exactly.
        stack = [(0, 0, self.precision)]
        best = 0
        while stack:
            q, h_q, prec = stack.pop()
            best = max(best, q)
            if prec < 2:
                return None
            K = prec - 1
            mod = p**K
            h_q_div = (h_q // p) % mod
            for r, s_value in enumerate(self._s_values(q, K)):
                n = p * q + r
                if n == 0 or n == q:
                    continue
                h_n = (h_q_div + s_value) % mod
                if h_n % p == 0:
                    stack.append((n, h_n, K))
        return best


def solve(p=137):
    precision = 8
    while True:
        q_max = _PadicHarmonicTree(p, precision).max_q()
        if q_max is not None:
            return p * q_max + p - 1
        precision *= 2


if __name__ == "__main__":
    print(solve())

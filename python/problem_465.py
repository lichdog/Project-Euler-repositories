"""Problem 465: Number of polar polygons with vertices in the square [-7^13,7^13]^2, modulo 10^9+7.
https://projecteuler.net/problem=465
Approach: A polar polygon is determined by choosing at most one lattice point on each ray from the origin, not all lying in any closed half-plane through the origin.  Counting ray choices by primitive direction gives P(n)=T-8*S1*sqrt(T)+4*S2-1, where T is a product over floor(n/m) weighted by phi(m), S1=n(n+1)/2, and S2=sum phi(m)*floor(n/m)^2.  Grouping by the value of floor(n/m) reduces everything to summatory totient values, computed by a sieve up to n^(2/3) plus the Du Jiao recurrence for the remaining large arguments, modulo 10^9+7 and modulo 10^9+6 for the exponents.
Answer: {ans}
"""
import math
import numpy as np

MOD = 1000000007
MODM1 = MOD - 1

def _phi_prefix(limit):
    """Prefix sums of phi up to limit, modulo MOD and MOD-1."""
    phi = np.arange(limit + 1, dtype=np.int64)
    residual = np.arange(limit + 1, dtype=np.int64)
    root = int(limit ** 0.5)
    is_prime = bytearray(b"\x01") * (root + 1)
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(root ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i:root + 1:i] = b"\x00" * ((root - i * i) // i + 1)
    for p in range(2, root + 1):
        if not is_prime[p]:
            continue
        phi[p::p] -= phi[p::p] // p
        power = p
        while power <= limit:
            residual[power::power] //= p
            if power > limit // p:
                break
            power *= p
    mask = residual > 1
    phi[mask] -= phi[mask] // residual[mask]
    phi[0] = 0
    if limit >= 1:
        phi[1] = 1
    prefix = np.cumsum(phi)
    return prefix % MOD, prefix % MODM1

def _mod_sum_products(a, b, mod):
    """sum(a*b) mod mod for int64 arrays with entries below mod."""
    products = a * b
    if len(products) == 0:
        return 0
    indices = np.arange(0, len(products), 8)
    chunk_sums = np.add.reduceat(products, indices)
    return int(np.sum(chunk_sums % mod) % mod)

class _SummatoryTotient:
    def __init__(self, n):
        self.n = n
        self.limit = min(n, int(n ** (2 / 3)) + 100)
        self.prefix_mod, self.prefix_modm1 = _phi_prefix(self.limit)
        self.large_t_max = n // self.limit if self.limit else 0
        self.large_mod = np.zeros(self.large_t_max + 1, dtype=np.int64)
        self.large_modm1 = np.zeros(self.large_t_max + 1, dtype=np.int64)
        for t in range(self.large_t_max, 0, -1):
            x = n // t
            if x <= self.limit:
                self.large_mod[t] = self.prefix_mod[x]
                self.large_modm1[t] = self.prefix_modm1[x]
            else:
                self.large_mod[t], self.large_modm1[t] = self._phi_large(x)

    def _lookup(self, xs):
        """Phi(xs) modulo MOD and MOD-1 for xs of the form floor(n/t)."""
        xs = np.asarray(xs, dtype=np.int64)
        out_mod = np.empty(len(xs), dtype=np.int64)
        out_modm1 = np.empty(len(xs), dtype=np.int64)
        small = xs <= self.limit
        if small.any():
            out_mod[small] = self.prefix_mod[xs[small]]
            out_modm1[small] = self.prefix_modm1[xs[small]]
        if (~small).any():
            t = self.n // xs[~small]
            out_mod[~small] = self.large_mod[t]
            out_modm1[~small] = self.large_modm1[t]
        return out_mod, out_modm1

    def _phi_large(self, x):
        b = math.isqrt(x)
        # Sum over l=2..b of Phi(x//l).
        if b >= 2:
            quotients = x // np.arange(2, b + 1, dtype=np.int64)
            phi_q_mod, phi_q_modm1 = self._lookup(quotients)
            sum1_mod = int(phi_q_mod.sum() % MOD)
            sum1_modm1 = int(phi_q_modm1.sum() % MODM1)
        else:
            sum1_mod = sum1_modm1 = 0
        # Sum over q < x/(b+1) of Phi(q) * #{l>b : x//l=q}.
        q_max = x // (b + 1)
        if q_max >= 1:
            q = np.arange(1, q_max + 1, dtype=np.int64)
            counts = x // q - np.maximum(b, x // (q + 1))
            phi_q_mod = self.prefix_mod[q]
            phi_q_modm1 = self.prefix_modm1[q]
            sum2_mod = _mod_sum_products(counts % MOD, phi_q_mod, MOD)
            sum2_modm1 = _mod_sum_products(counts % MODM1, phi_q_modm1, MODM1)
        else:
            sum2_mod = sum2_modm1 = 0
        triangular = x * (x + 1) // 2
        return ((triangular - sum1_mod - sum2_mod) % MOD,
                (triangular - sum1_modm1 - sum2_modm1) % MODM1)

    def phi(self, xs):
        return self._lookup(np.asarray(xs, dtype=np.int64))

def solve(n=7 ** 13):
    totient = _SummatoryTotient(n)
    # Intervals of m on which floor(n/m) is constant.
    root = math.isqrt(n)
    starts = np.unique(np.concatenate([
        np.arange(1, root + 2, dtype=np.int64),
        n // np.arange(1, root + 1, dtype=np.int64) + 1,
    ]))
    starts = starts[starts <= n]
    q = n // starts
    ends = n // q
    phi_end_mod, phi_end_modm1 = totient.phi(ends)
    phi_prev_mod, phi_prev_modm1 = totient.phi(starts - 1)
    delta_mod = (phi_end_mod - phi_prev_mod) % MOD
    delta_modm1 = (phi_end_modm1 - phi_prev_modm1) % MODM1

    q_mod = q % MOD
    s2 = _mod_sum_products(q_mod * q_mod % MOD, delta_mod, MOD)
    sqrt_t = 1
    for base, exponent in zip((1 + q) % MOD, (4 * delta_modm1) % MODM1):
        if base == 0:
            # Exponent is positive (phi sum over a nonempty interval),
            # unless the interval is empty, which it is not.
            sqrt_t = 0
            break
        sqrt_t = sqrt_t * pow(int(base), int(exponent), MOD) % MOD
    t_value = sqrt_t * sqrt_t % MOD
    s1 = (n % MOD) * ((n + 1) % MOD) % MOD * pow(2, MOD - 2, MOD) % MOD
    return (t_value - 8 * s1 % MOD * sqrt_t + 4 * s2 - 1) % MOD

if __name__ == "__main__":
    print(solve())

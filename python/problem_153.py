"""Problem 153: Sum, over n up to 10^8, the Gaussian-integer divisors of n with positive real part.
Approach: Group divisors by primitive direction; the resulting summatory functions are evaluated by grouping equal quotients and counting coprime lattice points.
Answer: 17971254122360635
"""
from math import gcd, isqrt
def solve():
    limit = 10 ** 8
    max_a = isqrt(limit)
    mu = [1] * (max_a + 1)
    mu[0] = 0
    primes = []
    composite = [False] * (max_a + 1)
    for i in range(2, max_a + 1):
        if not composite[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > max_a:
                break
            composite[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    divisors = [[] for _ in range(max_a + 1)]
    for d in range(1, max_a + 1):
        if mu[d]:
            for a in range(d, max_a + 1, d):
                divisors[a].append((d, mu[d]))
    small = 10 ** 6
    weight = [0] * (small + 1)
    for a in range(1, isqrt(small) + 1):
        for b in range(isqrt(small - a * a) + 1):
            if gcd(a, b) == 1:
                weight[a * a + b * b] += a if b == 0 else 2 * a
    prefix_weight = [0] * (small + 1)
    for i in range(1, small + 1):
        prefix_weight[i] = prefix_weight[i - 1] + weight[i]
    def primitive_weight(x):
        if x <= small:
            return prefix_weight[x]
        total = 0
        for a in range(1, isqrt(x) + 1):
            bound = isqrt(x - a * a)
            count = 0
            for d, m in divisors[a]:
                count += m * (2 * (bound // d) + 1)
            total += a * count
        return total
    sigma_small = 10 ** 4
    sigma = [0] * (sigma_small + 1)
    for d in range(1, sigma_small + 1):
        for multiple in range(d, sigma_small + 1, d):
            sigma[multiple] += d
    prefix_sigma = [0] * (sigma_small + 1)
    for i in range(1, sigma_small + 1):
        prefix_sigma[i] = prefix_sigma[i - 1] + sigma[i]
    def sigma_sum(x):
        if x <= sigma_small:
            return prefix_sigma[x]
        total, lo = 0, 1
        while lo <= x:
            q = x // lo
            hi = x // q
            total += q * (lo + hi) * (hi - lo + 1) // 2
            lo = hi + 1
        return total
    result, lo, previous = 0, 1, 0
    while lo <= limit:
        q = limit // lo
        hi = limit // q
        current = primitive_weight(hi)
        result += sigma_sum(q) * (current - previous)
        previous, lo = current, hi + 1
    return result
if __name__ == "__main__":
    print(solve())

"""Problem 528: Sum over k of bounded-variable solution counts S(10^k, k, k), modulo 1,000,000,007.
https://projecteuler.net/problem=528
Approach: Inclusion-exclusion over the upper bounds x_m <= b^m; each surviving term is a binomial coefficient C(N+k, k), evaluated as a degree-k polynomial in N modulo the prime.
"""
MOD = 1_000_000_007


def S(n, k, b, mod=MOD):
    bounds = [b**m + 1 for m in range(1, k + 1)]
    inv_fact_k = pow(_factorial(k), -1, mod)
    total = 0
    for mask in range(1 << k):
        offset = 0
        bits = 0
        for i in range(k):
            if mask >> i & 1:
                offset += bounds[i]
                bits += 1
        rest = n - offset
        if rest < 0:
            continue
        # C(rest + k, k) as a polynomial in rest, modulo the prime.
        term = inv_fact_k
        base = rest % mod
        for j in range(1, k + 1):
            term = term * (base + j) % mod
        total += -term if bits % 2 else term
    return total % mod


def _factorial(k):
    result = 1
    for i in range(2, k + 1):
        result *= i
    return result


def solve():
    return sum(S(10**k, k, k) for k in range(10, 16)) % MOD


if __name__ == "__main__":
    print(solve())

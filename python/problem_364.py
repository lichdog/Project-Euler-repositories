"""Problem 364: Count seat-filling orders under the comfortable-distance rules.
https://projecteuler.net/problem=364
Approach: The first phase chooses a maximal independent set.  Its gap sizes
determine the numbers of orders in all three phases, and summing over the
size of that set and the end gaps gives a one-dimensional factorial sum.
"""
MOD = 100_000_007


def solve(n=1_000_000):
    fact = [1] * (n + 2)
    for i in range(1, n + 2):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 2)
    inv_fact[n + 1] = pow(fact[n + 1], MOD - 2, MOD)
    for i in range(n + 1, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    def comb(a, b):
        if b < 0 or b > a:
            return 0
        return fact[a] * inv_fact[b] % MOD * inv_fact[a - b] % MOD

    total = 0
    pow2 = [1] * (n + 1)
    for i in range(1, n + 1):
        pow2[i] = pow2[i - 1] * 2 % MOD
    for k in range(1, n + 1):
        for e in range(3):
            a = n - 2 * k - e + 1  # internal gaps of size 2
            if a < 0 or a > k - 1:
                continue
            if k == 1 and n > 3:
                continue
            # C(k-1, a) C(2, e) k! (a+e)! 2^a (k-1)!
            term = comb(k - 1, a) * comb(2, e) % MOD
            term = term * fact[k] % MOD * fact[a + e] % MOD
            term = term * pow2[a] % MOD * fact[k - 1] % MOD
            total = (total + term) % MOD
    return total


if __name__ == "__main__":
    print(solve())

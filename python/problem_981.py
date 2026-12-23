"""Problem 981: Count neutral strings with given letter counts, summed over cube counts below 88, modulo 888888883.
Approach: The operations give a double cover of the Klein four group (letters anticommute up to a central sign); a string is neutral iff its counts have the same parity and inv + sum floor(count/2) is even. Counting strings by inversion parity via the q-multinomial at q=-1 gives a closed form in multinomial coefficients, evaluated with factorials modulo the prime modulus.
Answer: 794963735
Link: https://projecteuler.net/problem=981
"""
from math import factorial

MOD = 888888883

def neutral_exact(x, y, z):
    if not (x % 2 == y % 2 == z % 2):
        return 0
    total = factorial(x + y + z) // (factorial(x) * factorial(y) * factorial(z))
    if x % 2:
        return total // 2
    a, b, c = x // 2, y // 2, z // 2
    diff = factorial(a + b + c) // (factorial(a) * factorial(b) * factorial(c))
    return (total + (-1) ** (a + b + c) * diff) // 2

def solve():
    assert neutral_exact(2, 2, 2) == 42
    assert neutral_exact(8, 8, 8) == 4732773210
    cubes = [i ** 3 for i in range(88)]
    max_n = 3 * cubes[-1]
    fact = [1] * (max_n + 1)
    for i in range(1, max_n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (max_n + 1)
    inv_fact[max_n] = pow(fact[max_n], MOD - 2, MOD)
    for i in range(max_n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    def multinomial(a, b, c):
        return fact[a + b + c] * inv_fact[a] % MOD * inv_fact[b] % MOD * inv_fact[c] % MOD

    inv2 = (MOD + 1) // 2
    ans = 0
    for i, x in enumerate(cubes):
        for j, y in enumerate(cubes):
            if i % 2 != j % 2:
                continue
            for k, z in enumerate(cubes):
                if k % 2 != i % 2:
                    continue
                if i % 2:
                    term = multinomial(x, y, z)
                else:
                    # Here x, y, z are divisible by 8, so the sign
                    # (-1)**(x/2+y/2+z/2) in neutral_exact is +1.
                    term = multinomial(x, y, z) + multinomial(x // 2, y // 2, z // 2)
                ans = (ans + term * inv2) % MOD
    return ans

if __name__ == "__main__":
    print(solve())

"""Problem 188: Find the last eight digits of 1777 tetrated to height 1855.
Approach: Reduce the exponent modulo Euler's totient at each level, adding the totient back since the true exponent is far larger; the totient chain reaches 1 after a few steps.
Answer: 95962097
"""
def totient(m):
    result = m
    x = m
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            result -= result // p
        p += 1 if p == 2 else 2
    if x > 1:
        result -= result // x
    return result

def tetration(height, mod):
    if mod == 1:
        return 0
    if height == 1:
        return 1777 % mod
    if height == 2:
        return pow(1777, 1777, mod)
    phi = totient(mod)
    return pow(1777, tetration(height - 1, phi) + phi, mod)

def solve():
    return tetration(1855, 10 ** 8)
if __name__ == "__main__":
    print(solve())

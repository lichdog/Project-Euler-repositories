"""Problem 509: Winning positions in three-pile divisor Nim up to 123456787654321, modulo 1234567890.
https://projecteuler.net/problem=509
Approach: A pile of size m has Grundy number equal to the exponent of 2 in m (induction on the proper-divisor moves), so count triples by Grundy value and use a Walsh-Hadamard transform to count xor-zero triples.
"""


def grundy_counts(n):
    counts = [(n + 1) // 2]  # odd m, Grundy 0
    k = 1
    while (1 << k) <= n:
        counts.append(n // (1 << k) - n // (1 << (k + 1)))
        k += 1
    return counts


def losing(n):
    counts = grundy_counts(n)
    size = 1
    while size < len(counts):
        size *= 2
    a = counts + [0] * (size - len(counts))
    # Walsh-Hadamard transform (exact integers).
    step = 1
    while step < size:
        for i in range(0, size, 2 * step):
            for j in range(i, i + step):
                u, v = a[j], a[j + step]
                a[j], a[j + step] = u + v, u - v
        step *= 2
    # Inverse transform of the pointwise cube gives xor-convolution counts.
    a = [x ** 3 for x in a]
    step = 1
    while step < size:
        for i in range(0, size, 2 * step):
            for j in range(i, i + step):
                u, v = a[j], a[j + step]
                a[j], a[j + step] = u + v, u - v
        step *= 2
    return a[0] // size


def solve(n=123456787654321, mod=1234567890):
    return (n ** 3 - losing(n)) % mod


if __name__ == "__main__":
    print(solve())

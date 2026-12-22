"""Problem 122: Sum the minimum number of multiplications needed to compute x^k for k up to two hundred.
Approach: For each k, iterative-deepening search over addition chains between the doubling lower bound and the binary-method upper bound.
Answer: 1582
"""
import math


def chain_exists(k, length):
    chain = [1]

    def search():
        depth = len(chain) - 1
        remaining = length - depth
        last = chain[-1]
        if remaining == 0:
            return last == k
        if last * (1 << remaining) < k:
            return False
        if remaining == 1:
            return k - last in chain
        candidates = {x + y for x in chain for y in chain if last < x + y < k}
        for value in sorted(candidates, reverse=True):
            if value * (1 << (remaining - 1)) < k:
                break
            chain.append(value)
            if search():
                return True
            chain.pop()
        return False

    return search()


def minimum_multiplications(k):
    if k == 1:
        return 0
    lower = math.ceil(math.log2(k))
    upper = (k.bit_length() - 1) + (bin(k).count("1") - 1)
    for length in range(lower, upper):
        if chain_exists(k, length):
            return length
    return upper


def solve():
    return sum(minimum_multiplications(k) for k in range(1, 201))


if __name__ == "__main__":
    print(solve())

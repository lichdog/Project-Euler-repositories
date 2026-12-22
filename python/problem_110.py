"""Problem 110: Find the least n for which the unit-fraction equation in two variables has over four million solutions.
Approach: The solution count is (d(n^2)+1)/2, so minimise n over nonincreasing prime-exponent patterns whose divisor factor product is large enough.
Answer: 9350130049860600
"""
import math

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]


def least_n(need):
    # A greedy feasible exponent pattern gives an incumbent bound.
    exponents, divisor_factor = [], 1
    while divisor_factor < need:
        options = []
        for i, e in enumerate(exponents):
            gain = math.log((2 * e + 3) / (2 * e + 1)) / math.log(PRIMES[i])
            options.append((gain, i))
        gain = math.log(3) / math.log(PRIMES[len(exponents)])
        options.append((gain, len(exponents)))
        _, i = max(options)
        if i == len(exponents):
            exponents.append(1)
            divisor_factor *= 3
        else:
            divisor_factor = divisor_factor // (2 * exponents[i] + 1) * (2 * exponents[i] + 3)
            exponents[i] += 1
    best = [math.prod(p ** e for p, e in zip(PRIMES, exponents))]

    def search(index, max_exponent, n, divisor_factor):
        if divisor_factor >= need:
            best[0] = min(best[0], n)
            return
        if index == len(PRIMES):
            return
        prime = PRIMES[index]
        for e in range(max_exponent, -1, -1):
            value = n * prime ** e
            if value >= best[0]:
                continue
            search(index + 1, e, value, divisor_factor * (2 * e + 1))
            if e == 0:
                break

    search(0, 64, 1, 1)
    return best[0]


def solve():
    # (d(n^2) + 1) / 2 > 4000000 means d(n^2) >= 8000001.
    return least_n(8000001)


if __name__ == "__main__":
    print(solve())

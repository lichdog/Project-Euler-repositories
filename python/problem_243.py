"""Problem 243: Find the smallest denominator whose resilience phi(d)/(d-1) is below 15499/94744.
Approach: A minimal such d uses an initial segment of the primes, since replacing a prime factor by a smaller missing prime lowers d without raising resilience. Branch and bound over exponents of the first primes, comparing resilience by cross-multiplication.
Answer: 892371480
"""
def solve():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    best = [None]

    def search(index, d, phi):
        if phi * 94744 < 15499 * (d - 1):
            if best[0] is None or d < best[0]:
                best[0] = d
        if index == len(primes):
            return
        p = primes[index]
        value, phi_value = d, phi
        while True:
            value *= p
            phi_value *= p if value > d * p else p - 1
            if best[0] is not None and value >= best[0]:
                break
            search(index + 1, value, phi_value)

    search(0, 1, 1)
    return best[0]

if __name__ == "__main__":
    print(solve())

"""Problem 473: Sum of the positive integers up to 10^10 whose phigital (base-phi) representation is palindromic.
https://projecteuler.net/problem=473
Approach: Apart from 1, a palindromic phigital representation is symmetric about the point, so digits d_e for e>=1 (no two consecutive, d_0=0) contribute d_e*(phi^e+phi^(-e-1)).  The value is an integer exactly when a signed Fibonacci-weighted sum of the digits vanishes; a depth-first search over digit positions, pruned by the minimum and maximum balance still achievable from lower positions, enumerates all such digit strings with value at most 10^10.
Answer: {ans}
"""
import sys
sys.setrecursionlimit(10000)

def solve(limit=10 ** 10):
    fib = [0, 1]
    for _ in range(60):
        fib.append(fib[-1] + fib[-2])

    def coeff(e):
        return fib[e + 2] if e % 2 == 0 else -fib[e - 1]

    # Term for digit e is phi^e + phi^(-e-1); find the largest e that can
    # occur.  phi^48 already exceeds 10^10, and all terms are positive.
    h_max = 47
    while h_max > 1:
        # Lower bound phi^h > F_h (since phi^h = F_h*phi + F_{h-1}).
        if fib[h_max] <= limit:
            break
        h_max -= 1

    # min/max balance from positions 1..e given the digit above position e.
    min_part = [[0, 0] for _ in range(h_max + 1)]
    max_part = [[0, 0] for _ in range(h_max + 1)]
    for e in range(1, h_max + 1):
        for above in (0, 1):
            lo = [min_part[e - 1][0]]
            hi = [max_part[e - 1][0]]
            if above == 0:
                lo.append(coeff(e) + min_part[e - 1][1])
                hi.append(coeff(e) + max_part[e - 1][1])
            min_part[e][above] = min(lo)
            max_part[e][above] = max(hi)

    def value(digits):
        # Sum d_e*(phi^e+phi^(-e-1)) as A*phi+B; A must vanish.
        a = b = 0
        for e, d in enumerate(digits):
            if not d or e == 0:
                continue
            if e % 2 == 1:
                a += -fib[e - 1]
                b += fib[e - 1] + fib[e + 2]
            else:
                a += fib[e + 2]
                b += fib[e - 1] - fib[e + 2]
        assert a == 0
        return b

    total = 1  # n = 1, representation "1"
    for h in range(1, h_max + 1):
        digits = [0] * (h + 1)
        digits[h] = 1

        def dfs(e, above, balance):
            nonlocal total
            if e == 0:
                if balance == 0:
                    v = value(digits)
                    if v <= limit:
                        total += v
                return
            need = -balance
            if need < min_part[e][above] or need > max_part[e][above]:
                return
            digits[e] = 0
            dfs(e - 1, 0, balance)
            if above == 0:
                digits[e] = 1
                dfs(e - 1, 1, balance + coeff(e))
                digits[e] = 0

        dfs(h - 1, 1, coeff(h))
    return total

if __name__ == "__main__":
    print(solve())

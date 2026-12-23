"""Problem 664: How far a token can be pushed in the infinite token game.
https://projecteuler.net/problem=664
Approach: Weight a token at column x (first square right of the line is
x = 0) and row y by phi^(x-|y|), phi the golden ratio.  A move replaces
tokens of weights w and at least w/phi by one of weight at most phi*w, and
phi = 1 + 1/phi, so total weight never increases; infinitely many tokens
remain, so the inequality for a token F squares beyond the line is strict.
The initial total weight is phi^3 * sum_d d^n phi^(-d), giving
F(n) = ceil(log_phi of that weight), and the matching construction is the
standard greedy one for this potential.  The sum is evaluated by
log-sum-exp around its peak; the fractional part is far from an integer.
"""
import math

PHI = (1 + math.sqrt(5)) / 2


def max_reach(n):
    if n == 0:
        terms = [-d * math.log(PHI) for d in range(1, 10000)]
    else:
        peak = int(n / math.log(PHI))
        width = max(30000, int(30 * math.sqrt(n)) + 100)
        terms = [
            n * math.log(d) - d * math.log(PHI)
            for d in range(max(1, peak - width), peak + width + 1)
        ]
    top = max(terms)
    log_sum = top + math.log(math.fsum(math.exp(t - top) for t in terms))
    value = (log_sum + 3 * math.log(PHI)) / math.log(PHI)
    return math.ceil(value - 1e-9)


def solve():
    return max_reach(1_234_567)


if __name__ == "__main__":
    print(solve())

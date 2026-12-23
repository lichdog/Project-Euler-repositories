"""Problem 666: Extinction probability for polymorphic bacteria S_{500,10}.
https://projecteuler.net/problem=666
Approach: Extinction probabilities are the smallest fixed point of the
multitype branching-process generating functions, obtained by iterating
them from zero.  Each type's ten outcomes (die, clone, mutate, split into
three, spawn) are read from the pseudo-random sequence.  Decimal
arithmetic makes the rounded eight-decimal answer safe.
"""
from decimal import Decimal, getcontext

getcontext().prec = 40


def extinction(k, m):
    r = [0] * (k * m + 1)
    r[0] = 306
    for i in range(k * m):
        r[i + 1] = r[i] * r[i] % 10_007
    outcomes = []
    for i in range(k):
        row = []
        for j in range(m):
            q = r[i * m + j] % 5
            if q == 0:
                index = i
            elif q == 1:
                index = i
            elif q == 2:
                index = (2 * i) % k
            elif q == 3:
                index = (i * i + 1) % k
            else:
                index = (i + 1) % k
            row.append((q, index))
        outcomes.append(row)
    probs = [Decimal(0)] * k
    for _ in range(10000):
        new = []
        max_change = Decimal(0)
        for i in range(k):
            total = Decimal(0)
            for q, index in outcomes[i]:
                if q == 0:
                    total += 1
                elif q == 1:
                    total += probs[i] * probs[i]
                elif q == 2:
                    total += probs[index]
                elif q == 3:
                    total += probs[index] ** 3
                else:
                    total += probs[i] * probs[index]
            value = total / m
            new.append(value)
            max_change = max(max_change, abs(value - probs[i]))
        probs = new
        if max_change < Decimal("1e-30"):
            break
    return probs[0]


def solve():
    return f"{extinction(500, 10):.8f}"


if __name__ == "__main__":
    print(solve())

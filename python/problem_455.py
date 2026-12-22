"""Problem 455: Sum, for n up to one million, of the largest nine-digit fixed point of x -> n^x modulo 10^9.
https://projecteuler.net/problem=455
Approach: A solution is determined by its residue modulo 100; for each such residue there is exactly one candidate, and its remaining digits are forced one at a time by evaluating n^(a+10^k) modulo 10^(k+1), using that 10^k is a period of the exponent modulo 10^(k+1) once the exponent is large.  Candidates are checked directly.
Answer: {ans}
"""

def _candidates():
    cand = []
    for r in range(100):
        cand.append([a for a in range(100) if pow(r, a + 100, 100) == a])
    return cand

def f(n, cand=None):
    if cand is None:
        cand = _candidates()
    best = 0
    for a in cand[n % 100]:
        x = a
        for k in range(2, 9):
            x = pow(n, x + 10 ** k, 10 ** (k + 1))
        if x and pow(n, x, 10 ** 9) == x and x > best:
            best = x
    return best

def solve(limit=10 ** 6):
    cand = _candidates()
    return sum(f(n, cand) for n in range(2, limit + 1))

if __name__ == "__main__":
    print(solve())

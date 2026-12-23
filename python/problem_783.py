"""Expected sum of squared black-ball removals from an urn.

https://projecteuler.net/problem=783

Approach: track the first two moments of X_t, the number of black balls in
the urn just before the removal on turn t.  Conditional on X_t, the number
removed B_t is hypergeometric, giving E[B_t | X_t] and E[B_t^2 | X_t] as
quadratic polynomials in X_t; and X_{t+1} = X_t - B_t + k updates the
moments exactly.  Iterating n = 10^6 turns in double precision (checked
against Decimal arithmetic at smaller n; the value is far from a rounding
boundary) and accumulating E[B_t^2] gives E(n, k).

Answer: 136666597
"""


def E(n: int, k: int) -> float:
    d = 2.0 * k  # balls removed each turn
    ex = float(k)  # X_1 = k black balls added before first removal
    ex2 = float(k * k)
    total = 0.0
    for t in range(1, n + 1):
        N = (n + 2 - t) * k  # total balls before removal
        eb = d * ex / N
        # E[B(B-1)|X] = d(d-1) X(X-1) / (N(N-1))
        eb2 = d * (d - 1) * (ex2 - ex) / (N * (N - 1)) + eb
        total += eb2
        exb = d * ex2 / N  # E[X B]
        ex, ex2 = (
            ex - eb + k,
            (ex2 + 2 * k * ex + k * k) - 2 * (exb + k * eb) + eb2,
        )
    return total


def solve() -> int:
    ans = round(E(10**6, 10))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

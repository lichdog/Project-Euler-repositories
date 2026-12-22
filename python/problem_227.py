"""Problem 227: Find the expected number of rounds until one player in a circle of 100 holds both dice, to six decimal places.
Approach: Only the circular separation of the dice matters. Each die moves -1, 0 or +1 with probabilities 1/6, 4/6, 1/6, so the separation is a Markov chain on 1..50; solve its expected-absorption-time linear equations by Gaussian elimination.
Answer: 3780.618622
"""
def solve():
    n = 50
    # Difference of the two dice moves.
    transitions = {-2: 1 / 36, -1: 8 / 36, 0: 18 / 36, 1: 8 / 36, 2: 1 / 36}
    rows = [[0.0] * (n + 1) for _ in range(n)]
    for d in range(1, n + 1):
        row = rows[d - 1]
        row[d - 1] = 1.0
        row[n] = 1.0
        for delta, prob in transitions.items():
            nd = (d + delta) % 100
            nd = min(nd, 100 - nd)
            if nd > 0:
                row[nd - 1] -= prob
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(rows[r][col]))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        for j in range(col, n + 1):
            rows[col][j] /= divisor
        for r in range(n):
            if r != col and rows[r][col]:
                factor = rows[r][col]
                for j in range(col, n + 1):
                    rows[r][j] -= factor * rows[col][j]
    return f"{rows[n - 1][n]:.6f}"

if __name__ == "__main__":
    print(solve())

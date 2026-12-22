"""Problem 85: Find the grid area whose rectangle count is closest to two million.
Approach: Rectangle count factorises as triangular numbers in each dimension; scan sizes.
Answer: 2772
"""
def solve():
    best = None
    for m in range(1, 3000):
        tm = m * (m + 1) // 2
        for n in range(1, m + 1):
            count = tm * n * (n + 1) // 2
            diff = abs(count - 2_000_000)
            if best is None or diff < best[0]:
                best = (diff, m * n)
            if count > 2_000_000:
                break
        if tm > 2_000_000:
            break
    return best[1]
if __name__ == "__main__":
    print(solve())

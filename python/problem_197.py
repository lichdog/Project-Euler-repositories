"""Problem 197: Find u_n + u_{n+1} for n = 10^12 in the recursively defined sequence, to nine decimal places.
Approach: Iterate the recurrence from u_0 = -1 until it settles into its two-cycle, then pick the pair with the parity matching 10^12.
Answer: 1.710637717
"""
import math

def solve():
    u = -1.0
    seen = {}
    sequence = []
    while u not in seen:
        seen[u] = len(sequence)
        sequence.append(u)
        u = math.floor(2 ** (30.403243784 - u * u)) * 1e-9
    start = seen[u]
    cycle = sequence[start:]
    n = 10 ** 12
    u_n = cycle[(n - start) % len(cycle)]
    u_next = cycle[(n + 1 - start) % len(cycle)]
    return f"{u_n + u_next:.9f}"
if __name__ == "__main__":
    print(solve())

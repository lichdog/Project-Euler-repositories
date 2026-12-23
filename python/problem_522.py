"""Problem 522: Hilbert's blackout, F(12344321) modulo 135707531.
https://projecteuler.net/problem=522
Approach: For a functional digraph with no fixed points, the minimum number of rewires equals the number of indegree-zero floors plus the number of isolated directed-cycle components (with the single full cycle needing none).  Summing both quantities over all arrangements gives a closed form with one O(n) sum, evaluated modulo the prime 135707531.
"""
from array import array

MOD = 135707531


def F(n, mod=MOD):
    # Sum of indegree-zero counts: n (n-1) (n-2)^(n-1).
    total = n % mod * ((n - 1) % mod) % mod * pow(n - 2, n - 1, mod) % mod
    # Inverses 1..n modulo the prime, and n! along the way.
    inv = array("I", [0]) * (n + 1)
    inv[1] = 1
    fact_n = 1
    for i in range(2, n + 1):
        inv[i] = mod - (mod // i) * inv[mod % i] % mod
        fact_n = fact_n * i % mod
    # Isolated cycle components of size k = n-m (2 <= k <= n-1):
    # C(n,k) (k-1)! (m-1)^m = n! (m-1)^m / (m! (n-m)), summed over m.
    inv_fact_m = 1  # 1/m! for the current m, updated at the end of the loop
    for m in range(1, n - 1):
        inv_fact_m = inv_fact_m * inv[m] % mod
        if m >= 2:
            total = (total + fact_n * inv_fact_m % mod * inv[n - m] % mod
                     * pow(m - 1, m, mod)) % mod
    return total


def solve(n=12344321):
    return F(n)


if __name__ == "__main__":
    print(solve())

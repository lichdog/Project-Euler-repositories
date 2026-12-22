"""Problem 250: Count non-empty subsets of {n^n : n=1..250250} whose sum is divisible by 250, giving the last sixteen digits.
Approach: Dynamic programming over residues mod 250 with NumPy, reducing modulo 10^16 every ten elements to avoid 64-bit overflow; subtract the empty subset at the end.
Answer: 1425480602091519
"""
import numpy as np

def solve():
    modulus = 10 ** 16
    dp = np.zeros(250, dtype=np.uint64)
    dp[0] = 1
    for n in range(1, 250251):
        dp += np.roll(dp, pow(n, n, 250))
        if n % 10 == 0:
            dp %= modulus
    return f"{int(dp[0] % modulus) - 1:016d}"

if __name__ == "__main__":
    print(solve())

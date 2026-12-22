"""Problem 48: Find the last ten digits of the sum of i^i for i from 1 to 1000.
Approach: Use modular exponentiation with modulus 10^10 throughout.
Answer: 9110846700
"""

def solve():
    mod = 10 ** 10
    return sum(pow(i, i, mod) for i in range(1, 1001)) % mod

if __name__ == "__main__":
    print(solve())

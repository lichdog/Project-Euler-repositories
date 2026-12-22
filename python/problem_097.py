"""Problem 97: Find the last ten digits of a large non-Mersenne prime.
Approach: Modular exponentiation modulo 10^10.
Answer: 8739992577
"""
def solve():
    return (28433 * pow(2, 7830457, 10 ** 10) + 1) % 10 ** 10
if __name__ == "__main__":
    print(solve())

"""Problem 340: Last nine digits of a sum of values of a recursively defined crazy function.
https://projecteuler.net/problem=340
Approach: On each block where floor((b-n)/a)=k the function is n+4(k+1)(a-c)+kc; sum these blocks with arithmetic-series formulas.
"""


def S(a, b, c):
    d = a - c
    q, r = divmod(b, a)
    total = 0
    # Blocks k=0..q-1 each contain a values of n.
    total += q * a * (2 * b - a + 1) // 2
    total -= a * a * q * (q - 1) // 2
    total += a * (4 * d * q + (4 * d + c) * q * (q - 1) // 2)
    # Final partial block k=q, n=0..r.
    total += r * (r + 1) // 2
    total += (r + 1) * (4 * (q + 1) * d + q * c)
    return total


def solve():
    return f"{S(21**7, 7**21, 12**7) % 10**9:09d}"


if __name__ == "__main__":
    print(solve())

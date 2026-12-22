"""Problem 182: For RSA with p=1009 and q=3643, sum the exponents e giving the fewest unconcealed messages.
Approach: The unconcealed count for exponent e is (1+gcd(e-1,p-1))(1+gcd(e-1,q-1)); scan all e coprime to phi, track the minimum and sum the exponents attaining it.
Answer: 399788195976
"""
from math import gcd

def solve():
    p, q = 1009, 3643
    phi = (p - 1) * (q - 1)
    best = None
    total = 0
    for e in range(2, phi):
        if gcd(e, phi) != 1:
            continue
        count = (1 + gcd(e - 1, p - 1)) * (1 + gcd(e - 1, q - 1))
        if best is None or count < best:
            best, total = count, e
        elif count == best:
            total += e
    return total
if __name__ == "__main__":
    print(solve())

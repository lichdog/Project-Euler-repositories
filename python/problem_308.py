"""Problem 308: Iterations of Conway's Fractran prime generator until it first produces 2 raised to the 10001st prime. https://projecteuler.net/problem=308
Approach: Writing the state by prime exponents, the machine repeatedly reaches states (0,0,m,d,0,1,0,...) in the exponents of (2,3,5,7,11,13,17,19,23,29), testing candidate m against divisor d = m-1, m-2, ... until a divisor is found or d = 1 confirms m prime.  Collapsing the three repeating rule pairs in one such test gives its cost in closed form: 6m + 2*floor(m/d) + 2 steps if d does not divide m, an extra m+d+1 steps when d is the largest proper divisor and the machine moves to m+1, and 9m+4 steps for d = 1 when m is prime.  Summing these costs over all candidates up to the target prime, with divisor summatory grouping for the floor sums, gives the total.
Answer: 1539669807660924
"""
from math import isqrt

def _segment_costs(m, spf):
    """Total steps from state S(m, m-1) to S(m+1, m), for m >= 2.

    For prime m this includes producing 2^m and restarting; the caller
    adjusts the final prime, where the machine stops at the output.
    """
    if spf[m] == m:  # prime: d = m-1 .. 2, then d = 1
        # Sum_{d=2}^{m-1} floor(m/d) via the divisor summatory identity.
        s = isqrt(m)
        divisor_sum = 2 * sum(m // i for i in range(1, s + 1)) - s * s
        floor_sum = divisor_sum - m - 1
        return 6 * m * (m - 2) + 2 * floor_sum + 2 * (m - 2) + (9 * m + 4)
    largest = m // spf[m]  # largest proper divisor; d runs down to it
    # Sum_{d=largest}^{m-1} floor(m/d) by grouping equal quotients
    # (the quotient is at most spf[m] here, so there are few groups).
    floor_sum = 0
    d = largest
    while d < m:
        q = m // d
        d_max = min(m - 1, m // q)
        floor_sum += q * (d_max - d + 1)
        d = d_max + 1
    terms = m - largest
    cost = 6 * m * terms + 2 * floor_sum + 2 * terms
    cost += m + largest + 1  # extra cost when the divisor is found
    return cost

def solve():
    # 10001st prime.
    limit = 110000
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
            for j in range(p * p, limit + 1, p):
                if spf[j] == j:
                    spf[j] = p
    primes = [i for i in range(2, limit + 1) if sieve[i]]
    target = primes[10000]
    # Five steps from the seed 2 to the first test state S(2, 1).
    total = 5
    for m in range(2, target):
        total += _segment_costs(m, spf)
    # Final prime: tests d = target-1 .. 2, then S(target, 1) to the
    # output state 2^target takes 6*target + 2 steps.
    total += _segment_costs(target, spf) - (9 * target + 4) + (6 * target + 2)
    return total

if __name__ == "__main__":
    print(solve())

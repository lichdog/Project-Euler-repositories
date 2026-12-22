"""Problem 95: Find the smallest member of the longest amicable chain with elements below a million.
Approach: Sieve proper-divisor sums via smallest prime factors, then follow chains with visited-state marking.
Answer: 14316
"""
from array import array
def solve():
    limit = 1_000_000
    spf = array("i", [0]) * (limit + 1)
    primes = []
    for i in range(2, limit + 1):
        if spf[i] == 0:
            spf[i] = i
            primes.append(i)
        for p in primes:
            if p > spf[i] or i * p > limit:
                break
            spf[i * p] = p
    proper = array("i", [0]) * (limit + 1)
    for n in range(2, limit + 1):
        p, m, power_sum, power = spf[n], n, 1, 1
        while m % p == 0:
            m //= p
            power *= p
            power_sum += power
        sigma = power_sum if m == 1 else power_sum * (proper[m] + m)
        proper[n] = sigma - n
    state = bytearray(limit + 1)
    best_length, best_min = 0, None
    for start in range(2, limit + 1):
        if state[start]:
            continue
        chain, position, n = [], {}, start
        while 1 <= n <= limit and not state[n] and n not in position:
            position[n] = len(chain)
            chain.append(n)
            n = proper[n]
        if 1 <= n <= limit and n in position:
            cycle = chain[position[n]:]
            if len(cycle) > best_length:
                best_length, best_min = len(cycle), min(cycle)
        for node in chain:
            state[node] = 1
    return best_min
if __name__ == "__main__":
    print(solve())

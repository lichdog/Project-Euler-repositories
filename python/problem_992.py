"""Problem 992: Sum over s=0..4 of J(500,10^s), where J counts frog journeys with prescribed visit counts, modulo 987898789.
Approach: Visit counts determine the number of traversals of each edge in each direction once the finishing stone is fixed. Counting journeys is then counting Eulerian trails in a directed path multigraph, done with the BEST theorem; the required arborescence count for a path plus one extra edge has a closed form. Everything is evaluated modulo the prime 987898789.
Answer: 568021234
Link: https://projecteuler.net/problem=992
"""

MOD = 987898789

def _factorials(limit):
    fact = [1] * (limit + 1)
    for i in range(1, limit + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (limit + 1)
    inv_fact[limit] = pow(fact[limit], MOD - 2, MOD)
    for i in range(limit, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    return fact, inv_fact

def journey_count(n, k, fact, inv_fact):
    total = 0
    for finish in range(n + 1):
        # t[i] = traversals of edge i--i+1, from
        # t[i-1] + t[i] = 2*(k+i) - [finish == i] for 0 < i < n.
        t = []
        for i in range(n):
            if i == 0:
                t.append(2 * k - 1 - (finish == 0))
            else:
                t.append(2 * (k + i) - (finish == i) - t[-1])
        right = [(t[i] + (i < finish)) // 2 for i in range(n)]
        left = [(t[i] - (i < finish)) // 2 for i in range(n)]
        if any(v < 0 for v in right + left):
            continue
        visits_n = (t[-1] + 1) // 2 if finish == n else t[-1] // 2
        # Arborescences rooted at 0 in the path multigraph plus an
        # extra edge finish -> 0 (see derivation in report).
        pref = [1] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] * (left[i] % MOD) % MOD
        suff = [1] * (n + 1)
        for i in range(n - 1, -1, -1):
            suff[i] = suff[i + 1] * (left[i] % MOD) % MOD
        trees = pref[n]
        prod_right = 1
        for j in range(finish - 1, -1, -1):
            trees = (trees + pref[j] * prod_right % MOD * suff[finish]) % MOD
            prod_right = prod_right * (right[j] % MOD) % MOD
        if trees == 0:
            continue
        numerator = trees
        for i in range(n):
            numerator = numerator * fact[k + i - 1] % MOD
        if visits_n > 0:
            numerator = numerator * fact[visits_n - 1] % MOD
        for i in range(n):
            numerator = numerator * inv_fact[right[i]] % MOD * inv_fact[left[i]] % MOD
        total = (total + numerator) % MOD
    return total

def solve():
    fact, inv_fact = _factorials(20000)
    assert journey_count(3, 2, fact, inv_fact) == 17
    assert journey_count(6, 1, fact, inv_fact) == 1320
    assert journey_count(6, 5, fact, inv_fact) == 16793280
    return sum(journey_count(500, 10 ** s, fact, inv_fact) for s in range(5)) % MOD

if __name__ == "__main__":
    print(solve())

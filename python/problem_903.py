"""Problem 903: Sum over all permutations and all their powers of the lexicographic rank.
Approach: Write rank-1 as a weighted inversion count. For a pair of positions, symmetry under conjugation fixing the pair reduces the expected indicator to a few cycle events; summing over powers gives harmonic numbers and a divisor sum involving 1/lcm(a,b), evaluated for n=10^6 with a phi sieve and prefix harmonic sums, all modulo 1e9+7.
Answer: 128553191
Link: https://projecteuler.net/problem=903
"""

MOD = 1_000_000_007


def _phi_sieve(n):
    phi = list(range(n + 1))
    for p in range(2, n + 1):
        if phi[p] == p:
            step = p
            for j in range(p, n + 1, step):
                phi[j] -= phi[j] // p
    return phi


def solve(n=10**6):
    # Harmonic numbers and T(N) = sum_{x+y<=N} 1/(x*y), via
    # T(N)-T(N-1) = 2*H_{N-1}/N.
    inv = [0] * (n + 2)
    inv[1] = 1
    for i in range(2, n + 2):
        inv[i] = MOD - (MOD // i) * inv[MOD % i] % MOD
    H = [0] * (n + 1)
    for i in range(1, n + 1):
        H[i] = (H[i - 1] + inv[i]) % MOD
    T = [0] * (n + 1)
    for i in range(2, n + 1):
        T[i] = (T[i - 1] + 2 * H[i - 1] * inv[i]) % MOD
    phi = _phi_sieve(n)
    # L = sum_{a+b<=n} 1/lcm(a,b) = sum_k phi(k)/k^2 * T(floor(n/k))
    L = 0
    for k in range(1, n + 1):
        L = (L + phi[k] * inv[k] % MOD * inv[k] % MOD * T[n // k]) % MOD
    fact = 1
    for i in range(2, n + 1):
        fact = fact * i % MOD
    Hn = H[n]
    inv_n = inv[n]
    inv_nm1 = inv[n - 1]
    # F = sum_i P(pi^i(j)=j), G = sum_i P(pi^i(j)=t),
    # C = sum_i P(pi^i fixes j and t), D = sum_i P(pi^i swaps j,t),
    # each divided by n! in the expressions below (fact = n! mod MOD).
    F = fact * inv_n % MOD * Hn % MOD
    G = fact * inv_n % MOD * inv_nm1 % MOD * (n - Hn) % MOD
    D = fact * inv_n % MOD * inv_nm1 % MOD * inv[2] % MOD * H[n // 2] % MOD
    C = fact * inv_n % MOD * inv_nm1 % MOD * ((n - Hn) + L) % MOD
    inv2 = inv[2]
    # S(j,t) = B0 + (j-t)*delta  (sum over i of P(pi^i(j) > pi^i(t)))
    B0 = (fact * inv2 - F - G + (C + D) * inv2 + D
          + ((n - 1) * (F - C) + (n - 3) * (G - D)) * inv[n - 2]) % MOD
    delta = ((F - C) - (G - D)) * inv[n - 2] % MOD
    # W1 = sum_{j<t} (n-j)!, W2 = sum_{j<t} (n-j)! (j-t)
    # (n-j)! for j=n..1 is k! for k=0..n-1.
    W1 = 0
    W2 = 0
    fk = 1  # k!
    for k in range(0, n):
        if k:
            fk = fk * k % MOD
        # j = n-k, number of t>j is k, sum_{t>j}(j-t) = -k(k+1)/2
        W1 = (W1 + fk * k) % MOD
        W2 = (W2 - fk * (k * (k + 1) // 2)) % MOD
    total = (fact * fact + fact * (B0 * W1 + delta * W2)) % MOD
    return total


if __name__ == "__main__":
    print(solve())

"""Problem 609: Product of the counts p(10^8, k) over k, modulo 10^9+7,
for pi-sequences.
https://projecteuler.net/problem=609
Approach: A sequence is determined by u0 and its length, following
u, pi(u), pi^2(u), ... . Group starting values by m = pi(u0): the u0 with
given m form the interval from the m-th prime to just before the next
prime, containing one prime and the rest non-prime. For each m the chain
m, pi(m), pi^2(m), ... is followed for all m simultaneously with numpy,
accumulating how many non-prime terms each prefix contains, weighted by
the interval sizes.
"""
import numpy as np

MOD = 1_000_000_007


def sequence_counts(n):
    """p(n, k) for all k, as a list."""
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    is_prime = np.frombuffer(sieve, dtype=np.uint8)
    primes = np.flatnonzero(is_prime)
    m_max = len(primes)  # pi(n)

    gaps = np.empty(m_max, dtype=np.int64)
    gaps[:-1] = primes[1:] - primes[:-1]
    gaps[-1] = n - primes[-1] + 1
    weight_nonprime_start = gaps - 1

    # pi(x) and primality for x up to pi(n).
    pi_small = np.cumsum(is_prime[: m_max + 1]).astype(np.int64)
    is_nonprime = (is_prime[: m_max + 1] == 0)
    is_nonprime[0] = False

    v = np.arange(1, m_max + 1, dtype=np.int64)
    nonprime_prefix = is_nonprime[v].astype(np.int64)
    active = np.ones(m_max, dtype=bool)
    counts = np.zeros(64, dtype=np.int64)

    while active.any():
        c = nonprime_prefix[active]
        # u0 prime (one per m): total non-prime count is c.
        counts += np.bincount(c, minlength=64).astype(np.int64)
        # u0 non-prime: total is c + 1, weighted by interval sizes.
        weighted = np.bincount(
            c, weights=weight_nonprime_start[active].astype(np.float64),
            minlength=64,
        )
        counts[1:] += np.rint(weighted[:-1]).astype(np.int64)
        # Advance the chain: v -> pi(v), stopping before 0.
        v_next = pi_small[v]
        active = v_next >= 1
        nonprime_prefix = nonprime_prefix + is_nonprime[v_next]
        v = v_next
    return counts.tolist()


def solve():
    product = 1
    for count in sequence_counts(10**8):
        if count > 0:
            product = product * (count % MOD) % MOD
    return product


if __name__ == "__main__":
    print(solve())

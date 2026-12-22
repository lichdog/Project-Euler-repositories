"""Problem 468: Sum over B and r of the largest B-smooth divisor of binomial(11111111,r), modulo 1000000993.
https://projecteuler.net/problem=468
Approach: As B passes a prime p, each term is multiplied by p to the exponent of p in the binomial coefficient.  By Kummer's theorem that exponent counts, over prime powers q=p^k, the residues r mod q exceeding n mod q, so each prime power contributes range multiplications over periodic intervals.  A sqrt decomposition with lazy block multipliers maintains the array of current terms and its total after every prime stage, weighted by the gap to the next prime.
Answer: {ans}
"""
import numpy as np

MOD = 1000000993

def _primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]

def solve(n=11111111):
    block_size = 4096
    nblocks = (n + block_size) // block_size
    base = np.ones(n + 1, dtype=np.int64)
    lazy = np.ones(nblocks, dtype=np.int64)
    block_sum = np.array(
        [min(block_size, n + 1 - b * block_size) for b in range(nblocks)],
        dtype=np.int64)
    total = n + 1
    primes = _primes(n)
    answer = total  # B = 1 term
    block_start = np.arange(nblocks, dtype=np.int64) * block_size
    block_end = np.minimum(block_start + block_size - 1, n)
    block_len = block_end - block_start + 1
    for idx, p in enumerate(primes):
        power = p
        while power <= n:
            q = power
            t = n % q
            if q <= block_size:
                pattern = np.zeros(q, dtype=bool)
                pattern[t + 1:] = True
                mask = np.resize(pattern, n + 1)
                base[mask] = base[mask] * p % MOD
                padded = np.zeros(nblocks * block_size, dtype=np.int64)
                padded[:n + 1] = base
                block_sum = (padded.reshape(nblocks, block_size).sum(axis=1) % MOD
                             * lazy) % MOD
                total = int(block_sum.sum() % MOD)
            else:
                start_mod = block_start % q
                full = (start_mod > t) & (start_mod + block_len - 1 < q)
                # Covered residues in each block.
                cycles = block_len // q
                rem = block_len % q
                covered = cycles * (q - t - 1)
                end_mod = start_mod + rem - 1
                covered += np.where(
                    end_mod < q,
                    np.maximum(0, np.minimum(end_mod, q - 1)
                               - np.maximum(start_mod, t + 1) + 1),
                    np.maximum(0, q - np.maximum(start_mod, t + 1))
                    + np.maximum(0, end_mod - q - t))
                partial = (~full) & (covered > 0)
                if full.any():
                    total = (total + (p - 1) * int(block_sum[full].sum() % MOD)) % MOD
                    lazy[full] = lazy[full] * p % MOD
                    block_sum[full] = block_sum[full] * p % MOD
                for b in np.flatnonzero(partial):
                    lo = int(block_start[b])
                    hi = int(block_end[b])
                    residues = np.arange(lo, hi + 1) % q
                    segment = base[lo:hi + 1]
                    hit = residues > t
                    before = int(segment[hit].sum() % MOD)
                    segment[hit] = segment[hit] * p % MOD
                    delta = (p - 1) * before % MOD * int(lazy[b]) % MOD
                    total = (total + delta) % MOD
                    block_sum[b] = (block_sum[b] + delta) % MOD
            if power > n // p:
                break
            power *= p
        next_prime = primes[idx + 1] if idx + 1 < len(primes) else n + 1
        answer = (answer + (next_prime - p) * total) % MOD
    return answer

if __name__ == "__main__":
    print(solve())

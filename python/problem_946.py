"""Problem 946: Sum of the first 10^8 continued-fraction coefficients of a Mobius transform of alpha.
Approach: Gosper's algorithm maintains a 2x2 integer matrix for the transform while consuming
alpha's coefficients (blocks of ones of prime length separated by twos) and emitting beta's
coefficients whenever the floor is forced.  The matrix state before consuming a coefficient
takes only finitely many values in practice, so each block of ones is fast-forwarded by cycle
detection on that state, with exact accounting of emitted count and sum.
Answer: 585787007
Link: https://projecteuler.net/problem=946
"""


def _primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:n + 1:step] = b"\x00" * ((n - start) // step + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def _normalize(state):
    """Emit all forced beta coefficients; return (state, list of outputs)."""
    a, b, c, d = state
    out = []
    while c > 0 and c + d > 0:
        q1 = (a + b) // (c + d)
        q2 = a // c
        if q1 != q2:
            break
        q = q1
        out.append(q)
        a, b, c, d = c, d, a - q * c, b - q * d
    return (a, b, c, d), out


def _consume(state, t):
    a, b, c, d = state
    return _normalize((a * t + b, a, c * t + d, c))


def beta_coefficient_sum(n_out):
    state, out = _normalize((2, 3, 3, 2))
    total_count = 0
    total_sum = 0

    def add(outputs):
        nonlocal total_count, total_sum
        for q in outputs:
            if total_count >= n_out:
                return False
            total_count += 1
            total_sum += q
        return total_count < n_out

    if not add(out):
        return total_sum
    # First alpha coefficient is 2; then for each prime p: p ones, then a 2.
    state, out = _consume(state, 2)
    if not add(out):
        return total_sum
    for p in _primes_upto(300000):
        remaining = p
        seen = {}
        while remaining > 0:
            if state in seen:
                prev_remaining, prev_count, prev_sum = seen[state]
                cycle_len = prev_remaining - remaining
                cycle_count = total_count - prev_count
                cycle_sum = total_sum - prev_sum
                if cycle_len > 0:
                    skip = remaining // cycle_len
                    if cycle_count > 0:
                        # Do not skip past the requested number of outputs.
                        max_skip = (n_out - total_count) // cycle_count
                        if skip > max_skip:
                            skip = max_skip
                    if skip > 0:
                        remaining -= skip * cycle_len
                        total_count += skip * cycle_count
                        total_sum += skip * cycle_sum
                        if total_count >= n_out:
                            return total_sum
                        seen = {}
                        continue
            seen[state] = (remaining, total_count, total_sum)
            state, out = _consume(state, 1)
            remaining -= 1
            if not add(out):
                return total_sum
        state, out = _consume(state, 2)
        if not add(out):
            return total_sum
    raise RuntimeError("prime bound too small")


def solve():
    return beta_coefficient_sum(10 ** 8)


if __name__ == "__main__":
    print(solve())

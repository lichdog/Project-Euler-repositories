"""Problem 973: Expected total XOR score in the pile-merging game with 10^4 cards, modulo 10^9+7.
Approach: The score splits by bits; let A_b(n) be the expected number of rounds whose XOR has bit b set. Exact Markov-chain computations for n up to 24 (all bits) show A_b satisfies, for m = 2^b, the recurrence A(n) = 3A(n-1) - A(n-2) - ... - A(n-m+1) - 4A(n-m) + 4A(n-m-1) with A(n) = 0 for n < m, A(m) = 1, A(m+1) = 3. This recurrence is evaluated modulo 10^9+7 with a sliding prefix sum for each bit. Status: unverified - the recurrence is inferred from exact small cases rather than proved.
Answer: 427278142
Link: https://projecteuler.net/problem=973
"""
MOD = 10**9 + 7


def bit_count(b, n):
    """A_b(n) modulo MOD, for b >= 1, via the inferred recurrence."""
    m = 1 << b
    a = [0] * (n + 1)
    if m <= n:
        a[m] = 1
    if m + 1 <= n:
        a[m + 1] = 3
    prefix = [0] * (n + 1)
    for i in range(n + 1):
        prefix[i] = (a[i] + (prefix[i - 1] if i else 0)) % MOD
    for t in range(m + 2, n + 1):
        # Sum of A(t-2) .. A(t-m+1) from the prefix sums.
        window = (prefix[t - 2] - prefix[t - m]) % MOD if m > 2 else 0
        a[t] = (
            3 * a[t - 1]
            - window
            - 4 * a[t - m]
            + 4 * a[t - m - 1]
        ) % MOD
        prefix[t] = (prefix[t - 1] + a[t]) % MOD
    return a[n]


def expected_score(n):
    total = 0
    # Bit 0: the XOR is odd exactly when n is odd, and the expected number
    # of rounds is 2^(n-1) - 1.
    if n % 2 == 1:
        total += pow(2, n - 1, MOD) - 1
    b = 1
    while (1 << b) <= n:
        total = (total + (1 << b) * bit_count(b, n)) % MOD
        b += 1
    return total % MOD


def solve():
    return expected_score(10**4)


if __name__ == "__main__":
    print(solve())

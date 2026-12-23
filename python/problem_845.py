"""
Prime digit sum: find the 10^16-th positive integer with prime digit sum.
https://projecteuler.net/problem=845

Approach: digit DP.  Count, for each remaining length, how many suffixes
have each digit sum; then build the answer digit by digit from the most
significant side, skipping whole blocks of completions whose total digit
sum is prime.  Leading zeros are allowed in the fixed-width construction,
and the all-zero string is never counted since 0 is not prime.

Answer: 45009328011709400
"""

PRIMES = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
          61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
          131, 137, 139, 149, 151, 157}


def nth_with_prime_digit_sum(n: int) -> int:
    # counts[length][s] = number of length-digit strings with digit sum s.
    counts = [[1]]
    length = 0
    while True:
        # Number of length-digit strings (leading zeros allowed) whose
        # digit sum is prime; grow until it reaches n.
        total = sum(c for s, c in enumerate(counts[length]) if s in PRIMES)
        if total >= n:
            break
        prev = counts[length]
        nxt = [0] * (len(prev) + 9)
        for s, c in enumerate(prev):
            if c:
                for d in range(10):
                    nxt[s + d] += c
        counts.append(nxt)
        length += 1

    result = 0
    prefix_sum = 0
    for pos in range(length, 0, -1):
        remaining = pos - 1
        suffix_counts = counts[remaining]
        for d in range(10):
            block = sum(
                c for s, c in enumerate(suffix_counts)
                if prefix_sum + d + s in PRIMES
            )
            if n > block:
                n -= block
            else:
                result = result * 10 + d
                prefix_sum += d
                break
    return result


def solve() -> int:
    assert nth_with_prime_digit_sum(61) == 157
    assert nth_with_prime_digit_sum(10**8) == 403539364
    ans = nth_with_prime_digit_sum(10**16)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

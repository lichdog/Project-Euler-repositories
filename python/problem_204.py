"""Problem 204: Count generalised Hamming numbers of type 100 not exceeding 10^9.
Approach: Depth-first generation over the primes up to 100 in nondecreasing order, pruning products above 10^9; every generated product is counted once.
Answer: 2944730
"""
def solve():
    limit = 10 ** 9
    sieve = bytearray(b"\x01") * 101
    sieve[0:2] = b"\x00\x00"
    for i in range(2, 11):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(101) if sieve[i]]
    count = 0
    def dfs(start, current):
        nonlocal count
        count += 1
        for j in range(start, len(primes)):
            if current * primes[j] > limit:
                break
            dfs(j, current * primes[j])
    dfs(0, 1)
    return count
if __name__ == "__main__":
    print(solve())

"""Problem 912: Sum of squares of indices n up to 10^16 whose n-th integer without three consecutive binary ones is odd.
Approach: Find the bound B=s_N by binary search with an automaton count, then dynamic-program over the bits of B maintaining count, sum of ranks and sum of squared ranks of valid odd integers, where rank contributions are completion counts of the no-111 automaton. All arithmetic for the final sum is modulo 1e9+7.
Answer: 674045136
Link: https://projecteuler.net/problem=912
"""

MOD = 1_000_000_007


def _count_valid_upto(bound):
    """Count positive integers <= bound with no '111' in binary."""
    bits = bin(bound)[2:]
    dp = {(0, True): 1}
    for bit in bits:
        bb = int(bit)
        nd = {}
        for (run, tight), c in dp.items():
            for b in (0, 1):
                if tight and b > bb:
                    continue
                nr = run + 1 if b else 0
                if nr >= 3:
                    continue
                key = (nr, tight and b == bb)
                nd[key] = nd.get(key, 0) + c
        dp = nd
    return sum(dp.values()) - 1  # exclude zero


def _nth_valid(n):
    lo, hi = 1, 1
    while _count_valid_upto(hi) < n:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if _count_valid_upto(mid) >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo


def solve(n=10**16):
    bound = _nth_valid(n)
    bits = [int(c) for c in bin(bound)[2:]]
    length = len(bits)
    # comp[rem][run]: binary strings of length rem avoiding 111 given
    # a current run of `run` ones.
    comp = [[0] * 3 for _ in range(length + 1)]
    for run in range(3):
        comp[0][run] = 1
    for rem in range(1, length + 1):
        for run in range(3):
            comp[rem][run] = comp[rem - 1][0] + (
                comp[rem - 1][run + 1] if run < 2 else 0)
    # dp state (run, tight) -> (count, sum R, sum R^2) modulo MOD, where
    # R = 1 + sum of rank contributions; the true rank is R-1 (the
    # contributions count valid strings <= m including zero).
    dp = {(0, True): (1, 1, 1)}
    for idx, bb in enumerate(bits):
        rem = length - idx - 1
        nd = {}
        for (run, tight), (cnt, sr, sr2) in dp.items():
            for b in (0, 1):
                if tight and b > bb:
                    continue
                nr = run + 1 if b else 0
                if nr >= 3:
                    continue
                delta = comp[rem][0] % MOD if b == 1 else 0
                key = (nr, tight and b == bb)
                add = (cnt,
                       (sr + delta * cnt) % MOD,
                       (sr2 + 2 * delta * sr + delta * delta * cnt) % MOD)
                if key in nd:
                    oc, osr, osr2 = nd[key]
                    nd[key] = ((oc + add[0]) % MOD,
                               (osr + add[1]) % MOD,
                               (osr2 + add[2]) % MOD)
                else:
                    nd[key] = add
        dp = nd
    total = 0
    for (run, _tight), (cnt, sr, sr2) in dp.items():
        if run == 0:
            continue  # last bit 0: even
        total = (total + sr2 - 2 * sr + cnt) % MOD
    return total


if __name__ == "__main__":
    print(solve())

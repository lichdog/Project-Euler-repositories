"""Project Euler 868: Belfry Maths.
https://projecteuler.net/problem=868

Summary: position of NOWPICKBELFRYMATHS in plain-changes permutation order.
Approach: Steinhaus-Johnson-Trotter recursion: remove the largest letter,
rank the rest recursively to get the block index, and within the block the
largest letter sweeps left-to-right or right-to-left according to the block
parity.  This reproduces CBA at step 3 and BELFRY at step 59.
Answer: 3832914911887589
"""


def rank_sjt(p):
    if len(p) <= 1:
        return 0
    largest = max(p)
    pos = p.index(largest)
    block = rank_sjt(p[:pos] + p[pos + 1:])
    n = len(p)
    offset = (n - 1 - pos) if block % 2 == 0 else pos
    return block * n + offset


def solve():
    assert rank_sjt(list("CBA")) == 3
    assert rank_sjt(list("BELFRY")) == 59
    ans = rank_sjt(list("NOWPICKBELFRYMATHS"))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()

"""Problem 951: Count fair starting decks of 26 red and 26 black cards.
Approach: In a maximal monochromatic run of length L, let X_L be the number of
extra cards removed inside the run. The signed moment E[(-1)^X_L] satisfies
e_1=1, e_2=0 and e_L=(e_{L-1}-e_{L-2})/2 for L>=2, and is nonzero for L!=2
(the numerator of 2^L e_L is odd when L!=2, by induction on the recurrence
2^L e_L = 2^(L-1) e_{L-1} - 2^(L-2) e_{L-2} with the stated base cases).
Runs are independent and the first player wins iff the total number of extra
removals is odd, so the deck is fair iff some run has length exactly 2.
Hence F(n) = C(2n,n) minus the balanced decks with no run of length 2, which
are counted by a DP over reds/blacks used, last colour and current run length
(capped at 3), forbidding a colour change or the end after a run of 2.
Answer: 495568995495726
Link: https://projecteuler.net/problem=951
"""
from collections import defaultdict
from math import comb


def F(n):
    dp = defaultdict(int)
    dp[(1, 0, 0, 1)] = 1
    dp[(0, 1, 1, 1)] = 1
    for _ in range(1, 2 * n):
        nd = defaultdict(int)
        for (r, b, last, run), c in dp.items():
            for col in (0, 1):
                if col == 0 and r >= n:
                    continue
                if col == 1 and b >= n:
                    continue
                if col == last:
                    nrun = min(3, run + 1)
                else:
                    if run == 2:
                        continue
                    nrun = 1
                nd[(r + (col == 0), b + (col == 1), col, nrun)] += c
        dp = nd
    no_run_two = sum(c for (_, _, _, run), c in dp.items() if run != 2)
    return comb(2 * n, n) - no_run_two


def solve():
    return F(26)


if __name__ == "__main__":
    print(solve())

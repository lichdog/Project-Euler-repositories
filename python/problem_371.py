"""Problem 371: Expected licence plates seen before two numbers sum to 1000.
https://projecteuler.net/problem=371
Approach: Only the number of complementary pairs seen once and whether 500
has appeared matter; the expected remaining plates satisfy a backward
recurrence over those states.
"""


def solve():
    # E[i][s]: i pairs seen once, s = whether 500 has been seen.
    # Pairs are (1,999), ..., (499,501); 0 never helps.
    e_next = [0.0, 0.0]  # i = 499 handled in the loop from the top
    # We iterate i downwards keeping E[i+1][*].
    e_ip1 = [0.0, 0.0]
    for i in range(499, -1, -1):
        j = 499 - i  # unseen pairs
        e_cur = [0.0, 0.0]
        for s in (1, 0):
            # Draw probabilities out of 1000:
            # win: i complements + (1 if s else 0) for another 500
            # self: 0, repeats of seen singletons (i of them)
            # new pair: 2j numbers, moving to i+1
            # 500 if unseen: 1 number, moving to s=1
            numerator = 1000.0
            numerator += 2 * j * e_ip1[s]
            if not s:
                numerator += e_cur[1]
            denominator = 1000 - (1 + i)  # remove self-loop probability
            e_cur[s] = numerator / denominator
        e_ip1 = e_cur
    return f"{e_ip1[0]:.8f}"


if __name__ == "__main__":
    print(solve())

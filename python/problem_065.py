"""Digit sum of the numerator of the 100th convergent of e.

Approach: build the partial quotients 2; 1,2,1, 1,4,1, 1,6,1, ... and apply
the convergent recurrence with exact integers.
Answer: 272
"""


def solve():
    quotients = [2]
    k = 1
    while len(quotients) < 100:
        quotients += [1, 2 * k, 1]
        k += 1
    quotients = quotients[:100]
    p_prev, p = 1, quotients[0]
    for a in quotients[1:]:
        p_prev, p = p, a * p + p_prev
    return sum(map(int, str(p)))


if __name__ == "__main__":
    print(solve())

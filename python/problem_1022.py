"""Problem 1022: Count Silver tuples of lengths 2..25.
Approach: Separate the entries equal to 1 from the t entries x_i >= 2.
The equation becomes ones = (product x_i)/25 - sum x_i, so a tuple is
determined by a nondecreasing sequence x_1<=...<=x_t (t>=2) with product
divisible by 25 and 0 <= ones <= 25-t.  A depth-first search enumerates
such sequences; extending a sequence whose product exceeds 50 can only
increase the required number of ones, which gives the pruning bound, and
the small-product case is bounded directly.  The search finds S(2)=3.
Answer: 674
Link: https://projecteuler.net/problem=1022
"""


def count_tuples(max_k=25):
    total = 0

    def dfs(last, prod, summ, t):
        nonlocal total
        if t >= 2 and prod % 25 == 0:
            ones = prod // 25 - summ
            if 0 <= ones and t + ones <= max_k:
                total += 1
        if t >= max_k:
            return
        y = last
        while True:
            prod2 = prod * y
            summ2 = summ + y
            ones2 = prod2 / 25 - summ2
            if prod > 25 and prod2 >= 50 and ones2 > max_k - (t + 1):
                # ones2 increases with y, and any further entries increase
                # the required ones further (product already exceeds 50).
                break
            if prod <= 25 and ones2 < 0 and prod * y * y / 25 - (summ + 2 * y) > max_k:
                # Stopping gives negative ones (decreasing in y), and any
                # continuation needs more ones than allowed.
                break
            dfs(y, prod2, summ2, t + 1)
            y += 1

    dfs(2, 1, 0, 0)
    return total


def solve():
    return count_tuples(25)


if __name__ == "__main__":
    print(solve())

"""Problem 334: Number of chip-firing moves needed to stabilise a row of bowls of beans.
https://projecteuler.net/problem=334
Approach: The final occupied bowls form one interval with a single hole, determined by bean count and first moment; moves follow from the increase in second moment.
"""


def moves(piles):
    total = sum(piles)
    moment = sum(i * b for i, b in enumerate(piles))
    second = sum(i * i * b for i, b in enumerate(piles))
    # Final set is [L, L+total] with one hole h = L+d, where
    # moment = total*L + total*(total+1)/2 - d and 0 <= d < total.
    t = moment - total * (total + 1) // 2
    L = -((-t) // total)  # ceil(t/total)
    d = total * L - t
    h = L + d

    def square_sum_upto(n):
        return n * (n + 1) * (2 * n + 1) // 6

    final_second = square_sum_upto(L + total) - square_sum_upto(L - 1) - h * h
    return (final_second - second) // 2


def solve():
    piles = []
    t = 123456
    for _ in range(1500):
        if t % 2 == 0:
            t //= 2
        else:
            t = (t // 2) ^ 926252
        piles.append(t % 2048 + 1)
    return moves(piles)


if __name__ == "__main__":
    print(solve())

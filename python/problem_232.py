"""Problem 232: Find the probability that the second player wins a race to 100 points under optimal play, to eight decimal places.
Approach: Dynamic programming over both scores. The first player scores 1 on heads; the second chooses T tosses and scores 2^(T-1) only if all are heads. Eliminating the self-reference between the two turn states gives each cell from higher scores, so fill the table downwards.
Answer: 0.83648556
"""
def solve():
    target = 100
    # first[a][b] / second[a][b]: probability the second player eventually
    # wins with scores a, b and that player to move.
    first = [[0.0] * target for _ in range(target)]
    second = [[0.0] * target for _ in range(target)]
    for a in range(target - 1, -1, -1):
        for b in range(target - 1, -1, -1):
            next_second = 0.0 if a + 1 >= target else second[a + 1][b]
            best = 0.0
            for tosses in range(1, 9):
                prob = 2.0 ** -tosses
                gain = 2 ** (tosses - 1)
                success = 1.0 if b + gain >= target else first[a][b + gain]
                # second = prob*success + (1-prob)*first, and
                # first = (next_second + second)/2; solve for second.
                value = (prob * success + 0.5 * (1 - prob) * next_second) / (
                    1 - 0.5 * (1 - prob))
                best = max(best, value)
            second[a][b] = best
            first[a][b] = 0.5 * next_second + 0.5 * best
    return f"{first[0][0]:.8f}"

if __name__ == "__main__":
    print(solve())

"""Problem 205: Find the probability that nine four-sided dice beat six six-sided dice, to seven decimal places.
Approach: Convolve the two dice-total distributions exactly with integer counts and divide the winning outcomes by the total number of outcomes.
Answer: 0.5731441
"""
def distribution(dice, sides):
    dist = [1]
    for _ in range(dice):
        new = [0] * (len(dist) + sides)
        for total, count in enumerate(dist):
            for face in range(1, sides + 1):
                new[total + face] += count
        dist = new
    return dist

def solve():
    peter = distribution(9, 4)
    colin = distribution(6, 6)
    wins = sum(count * sum(colin[:total]) for total, count in enumerate(peter))
    return f"{wins / (4 ** 9 * 6 ** 6):.7f}"
if __name__ == "__main__":
    print(solve())

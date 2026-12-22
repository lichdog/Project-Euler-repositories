"""Problem 109: Count the distinct ways to finish a darts leg with a score below one hundred.
Approach: Enumerate one to three darts with the last a double, treating the order of the earlier darts as irrelevant.
Answer: 38182
"""


def solve():
    darts = [v for i in range(1, 21) for v in (i, 2 * i, 3 * i)] + [25, 50]
    doubles = [2 * i for i in range(1, 21)] + [50]
    count = 0
    for last in doubles:
        if last < 100:
            count += 1
        for i, first in enumerate(darts):
            if first + last < 100:
                count += 1
            for second in darts[i:]:
                if first + second + last < 100:
                    count += 1
    return count


if __name__ == "__main__":
    print(solve())

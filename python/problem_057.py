"""In the first 1000 convergents of sqrt(2), count numerators longer than
their denominators.

Approach: iterate the recurrence (p, q) -> (p + 2q, p + q) from 3/2 with
exact integers and compare digit counts.
Answer: 153
"""


def solve():
    p, q = 3, 2
    count = 0
    for _ in range(1000):
        if len(str(p)) > len(str(q)):
            count += 1
        p, q = p + 2 * q, p + q
    return count


if __name__ == "__main__":
    print(solve())

"""Problem 106: Count subset pairs of a twelve-element special sum set that still need their sums compared.
Approach: Assign each element to the first subset, the second, or neither; equal-size pairs need testing unless one dominates the other element by element.
Answer: 21384
"""


def solve():
    first, second = [], []
    count = 0

    def search(index, started):
        nonlocal count
        if index == 12:
            if first and len(first) == len(second):
                if not (all(x > y for x, y in zip(first, second))
                        or all(y > x for x, y in zip(first, second))):
                    count += 1
            return
        if abs(len(first) - len(second)) > 12 - index:
            return
        search(index + 1, started)
        first.append(index)
        search(index + 1, True)
        first.pop()
        if started:
            # The first chosen element is always in `first`, so each
            # unordered pair is counted once.
            second.append(index)
            search(index + 1, True)
            second.pop()

    search(0, False)
    return count


if __name__ == "__main__":
    print(solve())

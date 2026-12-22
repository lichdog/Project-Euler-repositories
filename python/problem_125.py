"""Problem 125: Sum the palindromic numbers below one hundred million that are sums of consecutive squares.
Approach: For each starting square, accumulate further squares until the limit, collecting distinct palindromic totals.
Answer: 2906969179
"""


def solve():
    limit = 10 ** 8
    values = set()
    start = 1
    while start * start + (start + 1) ** 2 < limit:
        total = start * start
        end = start
        while total < limit:
            end += 1
            total += end * end
            if total >= limit:
                break
            text = str(total)
            if text == text[::-1]:
                values.add(total)
        start += 1
    return sum(values)


if __name__ == "__main__":
    print(solve())

"""Add every number below 1000 divisible by 3 or by 5.

Approach: Arithmetic-series sums for 3, 5 and 15 combined by inclusion-exclusion.
Answer: 233168
"""
def series_sum(step, limit=1000):
    count = (limit - 1) // step
    return step * count * (count + 1) // 2

def solve():
    return series_sum(3) + series_sum(5) - series_sum(15)


if __name__ == "__main__":
    print(solve())

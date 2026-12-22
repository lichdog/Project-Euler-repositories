"""Sum of the six four-digit polygonal numbers (triangle through octagonal,
one of each) that form a cycle by matching last two digits to first two.

Approach: list the four-digit values of each polygonal type, index them by
their first two digits, and depth-first search a cycle using each type once,
fixing the triangle first to break rotational symmetry.
Answer: 28684
"""


def polygonal(sides):
    values = []
    n = 1
    while True:
        v = ((sides - 2) * n * n - (sides - 4) * n) // 2
        if v > 9999:
            return values
        if v >= 1000 and v % 100 >= 10:
            values.append(v)
        n += 1


def solve():
    by_type = {s: polygonal(s) for s in range(3, 9)}
    by_prefix = {}
    for s, values in by_type.items():
        for v in values:
            by_prefix.setdefault(v // 100, []).append((s, v))

    def search(chosen, used_types, used_values):
        if len(chosen) == 6:
            if chosen[-1] % 100 == chosen[0] // 100:
                return sum(chosen)
            return None
        for s, v in by_prefix.get(chosen[-1] % 100, []):
            if s not in used_types and v not in used_values:
                result = search(chosen + [v], used_types | {s},
                                used_values | {v})
                if result is not None:
                    return result
        return None

    for start in by_type[3]:
        result = search([start], {3}, {start})
        if result is not None:
            return result
    raise RuntimeError("not found")


if __name__ == "__main__":
    print(solve())

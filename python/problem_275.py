"""Problem 275: Count balanced sculptures of order 18 up to reflection.
Approach: After shifting down, count connected 18-cell polyominoes in the
upper half-plane containing the origin with x-coordinate sum zero, by width
and root position, using plug DP over frontier connectivity partitions
(transposed when that gives a smaller frontier).  Symmetric shapes are
counted separately by enumerating their right halves, and the reflection
quotient is (all + symmetric) / 2.
Answer: 15030564
"""
from functools import lru_cache


def canonical(labels):
    mapping = {}
    result = []
    for value in labels:
        if value == 0:
            result.append(0)
        else:
            if value not in mapping:
                mapping[value] = len(mapping) + 1
            result.append(mapping[value])
    return tuple(result)


@lru_cache(maxsize=None)
def transitions(labels, index):
    result = []
    above = labels[index]
    if above and labels.count(above) == 1:
        if all(value in (0, above) for value in labels):
            new_labels = list(labels)
            new_labels[index] = 0
            result.append((0, canonical(new_labels), 1))
    else:
        new_labels = list(labels)
        new_labels[index] = 0
        result.append((0, canonical(new_labels), 0))
    left = labels[index - 1] if index > 0 else 0
    new_labels = list(labels)
    if left and above and left != above:
        new_labels = [left if value == above else value
                      for value in new_labels]
        merged = left
    elif left or above:
        merged = left or above
    else:
        merged = max(labels) + 1
    new_labels[index] = merged
    result.append((1, canonical(new_labels), 0))
    return tuple(result)


def count_width(width, root, n):
    height = n - width + 1
    if height <= 0:
        return 0
    positions = []
    if width <= height:
        frontier = width
        for r in range(height):
            for c in range(width):
                positions.append((c, c - root,
                                  (1 if c == 0 else 0)
                                  | (2 if c == width - 1 else 0),
                                  r == 0 and c == root))
    else:
        frontier = height
        for c in range(width):
            for r in range(height):
                positions.append((r, c - root,
                                  (1 if c == 0 else 0)
                                  | (2 if c == width - 1 else 0),
                                  c == root and r == 0))
    min_add, max_add, has_left, has_right = [], [], [], []
    for pos in range(len(positions) + 1):
        xs = sorted(x for _, x, _, _ in positions[pos:])
        min_add.append([sum(xs[:r]) if r <= len(xs) else 10 ** 9
                        for r in range(n + 1)])
        max_add.append([sum(xs[-r:]) if r and r <= len(xs) else 0
                        for r in range(n + 1)])
        has_left.append(any(tb & 1 for _, _, tb, _ in positions[pos:]))
        has_right.append(any(tb & 2 for _, _, tb, _ in positions[pos:]))
    dp = {(tuple([0] * frontier), 0, 0, 0): 1}
    answer = 0
    for pos, (index, x, touch_bit, is_root) in enumerate(positions):
        ndp = {}
        remaining = len(positions) - pos - 1
        min_next, max_next = min_add[pos + 1], max_add[pos + 1]
        for (labels, cells, sum_x, touch), count in dp.items():
            for fill, new_labels, closes in transitions(labels, index):
                if fill:
                    if cells >= n:
                        continue
                    new_cells = cells + 1
                    new_sum = sum_x + x
                    new_touch = touch | touch_bit
                else:
                    if is_root or closes:
                        continue
                    new_cells, new_sum, new_touch = cells, sum_x, touch
                need = n - new_cells
                if need > remaining:
                    continue
                if new_sum + min_next[need] > 0:
                    continue
                if new_sum + max_next[need] < 0:
                    continue
                if not new_touch & 1 and not has_left[pos + 1]:
                    continue
                if not new_touch & 2 and not has_right[pos + 1]:
                    continue
                components = len(set(v for v in new_labels if v))
                if need < components - 1:
                    continue
                if new_cells == n:
                    if new_sum == 0 and new_touch == 3 and components == 1:
                        answer += count
                    continue
                key = (new_labels, new_cells, new_sum, new_touch)
                ndp[key] = ndp.get(key, 0) + count
        dp = ndp
        if not dp:
            break
    return answer


def count_all(n):
    total = 0
    for width in range(1, n + 1):
        for root in range(width):
            if root > width - 1 - root:
                continue
            left, right = root, width - 1 - root
            if width > 1 and width * (right - left) > 2 * (n - width) * left:
                continue
            value = count_width(width, root, n)
            total += value if root == width - 1 - root else 2 * value
    return total


def count_symmetric(n):
    width = height = 20
    neighbours = [0] * (width * height)
    weights = [0] * (width * height)
    for y in range(height):
        for x in range(width):
            i = y * width + x
            weights[i] = 1 if x == 0 else 2
            mask = 0
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < width and 0 <= ny < height:
                    mask |= 1 << (ny * width + nx)
            neighbours[i] = mask
    total = 0

    def dfs(shape, weight_sum, untried, excluded):
        nonlocal total
        if weight_sum == n:
            total += 1
            return
        while untried:
            lsb = untried & -untried
            cell = lsb.bit_length() - 1
            untried -= lsb
            if weight_sum + weights[cell] <= n:
                dfs(shape | lsb, weight_sum + weights[cell],
                    untried | (neighbours[cell] & ~shape & ~excluded & ~untried),
                    excluded)
            excluded |= lsb

    dfs(1, 1, neighbours[0], 0)
    return total


def solve():
    return (count_all(18) + count_symmetric(18)) // 2


if __name__ == "__main__":
    print(solve())

"""Problem 247: Find the position in greedy largest-first packing order of the last square with index (3,3) under the hyperbola y=1/x.
Approach: A square at corner (x,y) has side solving (x+s)(y+s)=1 and spawns right and top corners, forming a binary tree indexed by right/up step counts. The smallest (3,3) square over the 20 paths sets a size threshold; count tree nodes at least that large, pruning smaller subtrees since child squares are smaller.
Answer: 782252
"""
import itertools
import math

def _side(x, y):
    return (-(x + y) + math.sqrt((x - y) ** 2 + 4)) / 2

def solve():
    threshold = None
    for right_steps in itertools.combinations(range(6), 3):
        x, y = 1.0, 0.0
        for step in range(6):
            s = _side(x, y)
            if step in right_steps:
                x += s
            else:
                y += s
        size = _side(x, y)
        threshold = size if threshold is None else min(threshold, size)
    count = 0
    stack = [(1.0, 0.0)]
    while stack:
        x, y = stack.pop()
        s = _side(x, y)
        if s < threshold:
            continue
        count += 1
        stack.append((x + s, y))
        stack.append((x, y + s))
    return count

if __name__ == "__main__":
    print(solve())

"""Problem 395: Smallest area of an axis-parallel rectangle enclosing the 3-4-5 Pythagorean tree.
https://projecteuler.net/problem=395
Approach: The tree is the union of squares obtained by repeatedly applying
the two child-square transformations.  Each side of the bounding rectangle
is a support function of this union, computed by best-first branch and
bound over squares: a subtree rooted at a square of side s lies within
distance 5s of that square's origin, giving a valid upper bound that
prunes the search to a certified gap below 10^-12.
"""
import heapq
import math


def _children(node):
    (ox, oy), (exx, exy), (eyx, eyy) = node
    # Left child (leg of length 4/5): origin (0,1) in local coordinates,
    # axes (16/25, 12/25) and (-12/25, 16/25).
    left = (
        (ox + eyx, oy + eyy),
        (16 / 25 * exx + 12 / 25 * eyx, 16 / 25 * exy + 12 / 25 * eyy),
        (-12 / 25 * exx + 16 / 25 * eyx, -12 / 25 * exy + 16 / 25 * eyy),
    )
    # Right child (leg of length 3/5): origin (16/25, 37/25), axes
    # (9/25, -12/25) and (12/25, 9/25).
    right = (
        (ox + 16 / 25 * exx + 37 / 25 * eyx, oy + 16 / 25 * exy + 37 / 25 * eyy),
        (9 / 25 * exx - 12 / 25 * eyx, 9 / 25 * exy - 12 / 25 * eyy),
        (12 / 25 * exx + 9 / 25 * eyx, 12 / 25 * exy + 9 / 25 * eyy),
    )
    return left, right


def _support(dx, dy):
    """Maximum of dx*x + dy*y over the tree, for a unit axis direction."""

    def corner_best(node):
        (ox, oy), (exx, exy), (eyx, eyy) = node
        return max(
            dx * (ox + sx * exx + sy * eyx) + dy * (oy + sx * exy + sy * eyy)
            for sx in (0, 1)
            for sy in (0, 1)
        )

    def bound(node):
        side = math.hypot(node[1][0], node[1][1])
        return corner_best(node) + 5 * side

    root = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0))
    best = corner_best(root)
    pq = [(-bound(root), 0, root)]
    counter = 0
    while pq:
        neg_bound, _, node = heapq.heappop(pq)
        if -neg_bound - best < 1e-13:
            break
        for child in _children(node):
            best = max(best, corner_best(child))
            counter += 1
            heapq.heappush(pq, (-bound(child), counter, child))
    return best


def solve():
    width = _support(1, 0) + _support(-1, 0)
    height = _support(0, 1) + _support(0, -1)
    return f"{width * height:.10f}"


if __name__ == "__main__":
    print(solve())

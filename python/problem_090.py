"""Problem 90: Count pairs of six-digit dice that can display all square numbers below 100.
Approach: Enumerate all cube face sets, treating 6 and 9 as interchangeable, and test each pair.
Answer: 1217
"""
from itertools import combinations
def solve():
    squares = [(i * i // 10, i * i % 10) for i in range(1, 10)]
    cubes = []
    for faces in combinations(range(10), 6):
        s = set(faces)
        if 6 in s or 9 in s:
            s.update((6, 9))
        cubes.append(s)
    count = 0
    for i, first in enumerate(cubes):
        for second in cubes[i + 1:]:
            if all((a in first and b in second) or (a in second and b in first) for a, b in squares):
                count += 1
    return count
if __name__ == "__main__":
    print(solve())

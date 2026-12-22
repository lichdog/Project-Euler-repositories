"""Problem 161: Count tilings of a 9 by 12 rectangle with straight and L-shaped trominoes.
Approach: Profile dynamic programming cell by cell, with a bitmask of upcoming occupied cells and placements anchored at the first empty cell.
Answer: 20574308184277971
"""
def solve():
    width, height = 9, 12
    shapes = [[(1, 0), (2, 0)], [(0, 1), (0, 2)], [(1, 0), (0, 1)],
              [(1, 0), (1, 1)], [(0, 1), (1, 1)], [(-1, 1), (0, 1)]]
    states = {0: 1}
    for pos in range(width * height):
        x, y = pos % width, pos // width
        new_states = {}
        for mask, count in states.items():
            if mask & 1:
                key = mask >> 1
                new_states[key] = new_states.get(key, 0) + count
                continue
            for shape in shapes:
                new_mask, ok = mask, True
                for dx, dy in shape:
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < width and ny < height):
                        ok = False
                        break
                    offset = dy * width + dx
                    if new_mask >> offset & 1:
                        ok = False
                        break
                    new_mask |= 1 << offset
                if ok:
                    key = new_mask >> 1
                    new_states[key] = new_states.get(key, 0) + count
        states = new_states
    return states.get(0, 0)
if __name__ == "__main__":
    print(solve())

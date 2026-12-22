"""Problem 96: Solve fifty Sudoku grids and sum the three-digit numbers in their top-left corners.
Approach: Backtracking with row/column/box bitmasks, always branching on the most constrained cell.
Answer: 24702
"""
from pathlib import Path
def solve_grid(grid):
    rows, cols, boxes, cells = [0] * 9, [0] * 9, [0] * 9, []
    for i in range(9):
        for j in range(9):
            value = grid[i][j]
            if value:
                bit = 1 << value
                rows[i] |= bit; cols[j] |= bit; boxes[i // 3 * 3 + j // 3] |= bit
            else:
                cells.append((i, j))
    def search(k):
        if k == len(cells):
            return True
        best_idx, best_options = -1, None
        for idx in range(k, len(cells)):
            i, j = cells[idx]
            used = rows[i] | cols[j] | boxes[i // 3 * 3 + j // 3]
            options = [d for d in range(1, 10) if not used >> d & 1]
            if best_options is None or len(options) < len(best_options):
                best_idx, best_options = idx, options
                if len(options) <= 1:
                    break
        cells[k], cells[best_idx] = cells[best_idx], cells[k]
        i, j = cells[k]
        box = i // 3 * 3 + j // 3
        for d in best_options:
            bit = 1 << d
            grid[i][j] = d
            rows[i] |= bit; cols[j] |= bit; boxes[box] |= bit
            if search(k + 1):
                return True
            rows[i] &= ~bit; cols[j] &= ~bit; boxes[box] &= ~bit
            grid[i][j] = 0
        cells[k], cells[best_idx] = cells[best_idx], cells[k]
        return False
    search(0)
    return grid[0][0] * 100 + grid[0][1] * 10 + grid[0][2]
def solve():
    path = Path(__file__).resolve().parent / "data" / "0096_sudoku.txt"
    lines = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    total, i = 0, 0
    while i < len(lines):
        if lines[i].startswith("Grid"):
            grid = [[int(ch) for ch in lines[i + 1 + r]] for r in range(9)]
            total += solve_grid(grid)
            i += 10
        else:
            i += 1
    return total
if __name__ == "__main__":
    print(solve())

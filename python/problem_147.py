"""Problem 147: Sum rectangle counts over all cross-hatched grids up to 47 by 43.
Approach: Upright rectangles choose two grid lines each way; diagonal rectangles are counted by their scaled bounding-square side, with a parity correction.
Answer: 846910284
"""
def rectangles(width, height):
    total = width * (width + 1) // 2 * (height * (height + 1) // 2)
    diagonal = 0
    for side in range(2, 2 * min(width, height) + 1):
        term = (side - 1) * (2 * width - side + 1) * (2 * height - side + 1)
        if side % 2 == 0:
            term -= 1
        diagonal += term // 2
    return total + diagonal
def solve():
    return sum(rectangles(width, height) for width in range(1, 48) for height in range(1, 44))
if __name__ == "__main__":
    print(solve())

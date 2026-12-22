"""Problem 173: Count square laminae that can be formed using up to one million tiles.
Approach: Parametrise by thickness and hole side; the tile count is four times thickness times thickness plus hole side.
Answer: 1572729
"""
def solve():
    total, thickness = 0, 1
    while thickness * (thickness + 1) <= 250000:
        total += 250000 // thickness - thickness
        thickness += 1
    return total
if __name__ == "__main__":
    print(solve())

"""Problem 244: Sum the checksums of the shortest slider-puzzle paths between two given 4x4 red/blue configurations.
Approach: Encode a state as a 16-bit mask of red tiles plus the hole position. Breadth-first search from the target gives distances; then walk from the start along moves that decrease the distance, accumulating the checksum of the tile-slide letters.
Answer: 96356848
"""
from collections import deque

def solve():
    start_mask = sum(1 << i for i in (1, 4, 5, 8, 9, 12, 13))
    target_mask = sum(1 << i for i in (2, 5, 7, 8, 10, 13, 15))
    # Neighbours of each hole position, with the letter for the tile
    # sliding into the hole from that neighbour.
    neighbours = []
    for hole in range(16):
        row, col = divmod(hole, 4)
        options = []
        if col < 3:
            options.append((hole + 1, ord("L")))
        if col > 0:
            options.append((hole - 1, ord("R")))
        if row < 3:
            options.append((hole + 4, ord("U")))
        if row > 0:
            options.append((hole - 4, ord("D")))
        neighbours.append(options)

    def move(state, neighbour):
        mask, hole = state >> 4, state & 15
        if mask >> neighbour & 1:
            mask ^= (1 << hole) | (1 << neighbour)
        return (mask << 4) | neighbour

    start = start_mask << 4
    target = target_mask << 4
    distance = {target: 0}
    queue = deque([target])
    while queue:
        state = queue.popleft()
        for neighbour, _ in neighbours[state & 15]:
            nxt = move(state, neighbour)
            if nxt not in distance:
                distance[nxt] = distance[state] + 1
                queue.append(nxt)

    total = 0
    stack = [(start, 0)]
    while stack:
        state, checksum = stack.pop()
        if state == target:
            total += checksum
            continue
        for neighbour, letter in neighbours[state & 15]:
            nxt = move(state, neighbour)
            if distance[nxt] == distance[state] - 1:
                stack.append((nxt, (243 * checksum + letter) % 100000007))
    return total

if __name__ == "__main__":
    print(solve())

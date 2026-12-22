"""Problem 265: Sum the binary circles of order 5.
Approach: Depth-first construction of the 32-bit circle starting with five
zeroes, keeping every length-5 window distinct and checking the wrap-around
windows at the end.
Answer: 209110240768
"""


def solve():
    n = 5
    length = 1 << n
    sequence = [0] * n
    used = {0}
    total = 0

    def dfs(pos):
        nonlocal total
        if pos == length:
            windows = set()
            for i in range(length):
                value = 0
                for j in range(n):
                    value = (value << 1) | sequence[(i + j) % length]
                windows.add(value)
            if len(windows) == length:
                value = 0
                for bit in sequence:
                    value = (value << 1) | bit
                total += value
            return
        for bit in (0, 1):
            sequence.append(bit)
            value = 0
            for b in sequence[-n:]:
                value = (value << 1) | b
            if value not in used:
                used.add(value)
                dfs(pos + 1)
                used.remove(value)
            sequence.pop()

    dfs(n)
    return total


if __name__ == "__main__":
    print(solve())

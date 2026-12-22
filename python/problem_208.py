"""Problem 208: Count 70-arc robot journeys, each arc turning 72 degrees left or right, that return to the starting position.
Approach: Dynamic programming over heading and position written in the basis 1, z, z^2, z^3 of the fifth roots of unity, where each arc adds a difference of two basis vectors; states are packed into single integers for speed.
Answer: 331951449665644800
"""
def solve():
    def vec(e):
        e %= 5
        if e < 4:
            v = [0] * 4
            v[e] = 1
            return v
        return [-1] * 4
    # Packed key: four base-512 position coordinates (offset by 256), times 5 plus heading.
    deltas = []
    for h in range(5):
        row = []
        for turn in (1, -1):
            if turn == 1:
                d = [vec(h)[i] - vec(h + 1)[i] for i in range(4)]
                nh = (h + 1) % 5
            else:
                d = [vec(h - 1)[i] - vec(h)[i] for i in range(4)]
                nh = (h - 1) % 5
            code = ((d[0] * 512 + d[1]) * 512 + d[2]) * 512 + d[3]
            row.append(code * 5 + (nh - h))
        deltas.append(row)
    start_code = ((256 * 512 + 256) * 512 + 256) * 512 + 256
    dp = {start_code * 5: 1}
    for _ in range(70):
        nd = {}
        get = nd.get
        for key, count in dp.items():
            d1, d2 = deltas[key % 5]
            k = key + d1
            nd[k] = get(k, 0) + count
            k = key + d2
            nd[k] = get(k, 0) + count
        dp = nd
    return sum(count for key, count in dp.items() if key // 5 == start_code)
if __name__ == "__main__":
    print(solve())

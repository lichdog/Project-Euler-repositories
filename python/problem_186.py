"""Problem 186: Count successful calls until 99 percent of a million subscribers are connected to the Prime Minister's number.
Approach: Generate the lagged-Fibonacci caller sequence and maintain connectivity with union-find, tracking the size of the Prime Minister's component until it reaches 990000.
Answer: 2325629
"""
def solve():
    n = 10 ** 6
    seq = [(100003 - 200003 * k + 300007 * k ** 3) % n for k in range(1, 56)]
    append = seq.append
    for i in range(55, 4700000):
        append((seq[i - 24] + seq[i - 55]) % n)
    parent = list(range(n))
    size = [1] * n
    pm_root = 524287
    calls = 0
    for idx in range(0, len(seq) - 1, 2):
        a, b = seq[idx], seq[idx + 1]
        if a == b:
            continue
        calls += 1
        ra = a
        while parent[ra] != ra:
            parent[ra] = parent[parent[ra]]
            ra = parent[ra]
        rb = b
        while parent[rb] != rb:
            parent[rb] = parent[parent[rb]]
            rb = parent[rb]
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            if rb == pm_root:
                pm_root = ra
            if size[pm_root] >= 990000:
                return calls
    raise RuntimeError("sequence too short")
if __name__ == "__main__":
    print(solve())

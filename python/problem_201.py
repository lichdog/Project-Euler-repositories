"""Problem 201: Sum the sums attained by exactly one 50-element subset of the first 100 squares.
Approach: Dynamic programming over subset size with two bitsets per size, recording sums seen once and sums seen at least twice; adding a square shifts the bitsets.
Answer: 115039000
"""
def solve():
    once = [0] * 51
    many = [0] * 51
    once[0] = 1
    for i in range(1, 101):
        v = i * i
        for k in range(min(i, 50), 0, -1):
            add_once = once[k - 1] << v
            add_many = many[k - 1] << v
            many[k] |= (once[k] & add_once) | add_many
            once[k] = (once[k] | add_once) & ~many[k]
    total = 0
    bits = once[50]
    while bits:
        lsb = bits & -bits
        total += lsb.bit_length() - 1
        bits ^= lsb
    return total
if __name__ == "__main__":
    print(solve())

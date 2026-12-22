"""Problem 32: Sum distinct products whose multiplicand, multiplier and product use digits 1-9 exactly once.
Approach: Only 1x4-digit and 2x3-digit factor pairs can give a 4-digit pandigital product; test those.
Answer: 45228
"""

def is_pandigital(a, b, c):
    s = f"{a}{b}{c}"
    return len(s) == 9 and set(s) == set("123456789")

def solve():
    products = set()
    for a in range(1, 100):
        start = 1234 if a < 10 else 123
        end = 9877 if a < 10 else 988
        for b in range(start, end):
            c = a * b
            if c > 9876:
                break
            if is_pandigital(a, b, c):
                products.add(c)
    return sum(products)

if __name__ == "__main__":
    print(solve())

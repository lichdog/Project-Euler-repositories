"""Find the largest palindrome made by multiplying two three-digit numbers.

Approach: Search factor pairs from the top down, pruning pairs that cannot beat the best palindrome found.
Answer: 906609
"""
def solve():
    best = 0
    for a in range(999, 99, -1):
        if a * 999 <= best:
            break
        for b in range(999, a - 1, -1):
            product = a * b
            if product <= best:
                break
            text = str(product)
            if text == text[::-1]:
                best = product
    return best


if __name__ == "__main__":
    print(solve())

"""Problem 174: Count tile totals up to one million that form a square lamina in between one and ten ways.
Approach: Lamina tile counts are four times a product of two unequal factors; sieve the number of factor pairs for each product.
Answer: 209566
"""
def solve():
    limit = 250000
    representations = [0] * (limit + 1)
    factor = 1
    while factor * factor < limit:
        for other in range(factor + 1, limit // factor + 1):
            representations[factor * other] += 1
        factor += 1
    return sum(1 for count in representations[1:] if 1 <= count <= 10)
if __name__ == "__main__":
    print(solve())

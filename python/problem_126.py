"""Problem 126: Find the smallest layer size that occurs for exactly 1000 cuboids.
Approach: For sides x<=y<=z the layer sizes are quadratic in the layer number; count all values up to a doubling bound.
Answer: 18522
"""
def solve():
    bound = 10000
    while True:
        counts = [0] * (bound + 1)
        x = 1
        while 6 * x * x <= bound:
            y = x
            while 2 * y * y + 4 * x * y <= bound:
                z = y
                while 2 * (x * y + z * (x + y)) <= bound:
                    value = 2 * (x * y + y * z + z * x)
                    step = 4 * (x + y + z)
                    while value <= bound:
                        counts[value] += 1
                        value += step
                        step += 8
                    z += 1
                y += 1
            x += 1
        for value in range(bound + 1):
            if counts[value] == 1000:
                return value
        bound *= 2
if __name__ == "__main__":
    print(solve())

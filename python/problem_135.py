"""Problem 135: Count n below one million with exactly ten representations from squares of an arithmetic progression.
Approach: With middle term u and v=4d-u the value factors as n=uv with v<3u and u+v divisible by 4; count such factor pairs by sieving over u.
Answer: 4989
"""
def solve():
    limit = 1000000
    counts = [0] * limit
    for u in range(1, limit):
        max_v = min(3 * u - 1, (limit - 1) // u)
        v = (-u) % 4
        if v == 0:
            v = 4
        while v <= max_v:
            counts[u * v] += 1
            v += 4
    return sum(1 for count in counts if count == 10)
if __name__ == "__main__":
    print(solve())
